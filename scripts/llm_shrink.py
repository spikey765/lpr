"""Shrink an SMT-LIB bug file further with LLM-proposed edits.

Usage (from root):
    LPR_MODEL=gemini-3.5-flash python3 scripts/llm_shrink.py cases/CASE [START_FILE] [ROUNDS] [PATIENCE]

Reads:   LLM api key, cases/CASE/test.sh, START_FILE (default cases/CASE/ddsmt_best.smt2)
Calls:   the Gemini API, and cases/CASE/test.sh (which runs the buggy solver in bin/)
Writes:  cases/CASE/runs/<model>_edits[_N]/log.json, edits.json, best.smt2
"""

import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

# --- Settings -----------------------------------------------------------------------------------------------

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ENV_FILE = os.path.join(ROOT, ".env")
if os.path.isfile(ENV_FILE):
    for line in open(ENV_FILE):
        if "=" in line and not line.startswith("#"):
            name, value = line.strip().split("=", 1)
            os.environ.setdefault(name, value.strip("\"'"))

case = sys.argv[1].rstrip("/")
start = sys.argv[2] if len(sys.argv) > 2 else os.path.join(case, "ddsmt_best.smt2")
rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 10    # at most 10 LLM calls
patience = int(sys.argv[4]) if len(sys.argv) > 4 else 3   # stop after 3 consecutive rounds w/ nothing kept
model = os.environ.get("LPR_MODEL", "gemini-3.5-flash")
temperature = float(os.environ.get("LPR_TEMP", "0.7"))     # higher = more varied edits
thinking = os.environ.get("LPR_THINKING", "1024")          # thinking-token budget; "default" = the model's own setting

# Read env vars
key = re.sub(r"[^A-Za-z0-9._-]", "", os.environ.get("GEMINI_API_KEY", ""))
if len(key) < 20:
    sys.exit("GEMINI_API_KEY missing: put GEMINI_API_KEY=... in " + ENV_FILE)

test = os.path.abspath(os.path.join(case, "test.sh"))

# Each run gets its own folder, e.g. runs/gemini-3.5-flash_edits, then _edits_2, _edits_3 ...
base = os.path.join(case, "runs", model + "_edits")
out = base
n = 2
while os.path.exists(out):
    out = "%s_%d" % (base, n)
    n += 1
os.makedirs(out)
candidate_file = os.path.abspath(os.path.join(out, "candidate.smt2"))


# --- Size measure ------------------------------------------------------------------------------------------------

# Size = number of SMT-LIB tokens: brackets, symbols, numbers, strings. Spaces and comments do not count,
# s.th. an edit that only deletes whitespace is not progress (bytes would reward it, tokens do not).
TOKEN = re.compile(r'\(|\)|\|[^|]*\||"(?:[^"]|"")*"|;[^\n]*|[^\s()]+')


def tokens(text):
    return sum(1 for t in TOKEN.findall(text) if not t.startswith(";"))


def normalise(text):
    """Rewrite the file in one fixed layout: one command per line, single spaces, no comments.
    This is the layout ddSMT writes, so byte sizes are comparable with ddSMT's and with each other."""
    lines, line, depth = [], "", 0
    for t in TOKEN.findall(text):
        if t.startswith(";"):
            continue
        if t == ")":
            line += ")"
            depth -= 1
        else:
            if line and not line.endswith("("):
                line += " "
            line += t
            if t == "(":
                depth += 1
        if depth == 0 and line:
            lines.append(line)
            line = ""
    return "\n".join(lines) + "\n"


def nbytes(text):
    """Size in bytes after normalising the layout (so deleted spaces do not count as progress)."""
    return len(normalise(text).encode())


# --- LLM call + bug test --------------------------------------------------------------------------------------

def bug(path):
    """Run the case's bug test. Exit code 0 means the original failure still happens."""
    result = subprocess.run([test, os.path.abspath(path)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result.returncode == 0


def ask(prompt):
    """Send one prompt to Gemini and return its text answer, or None if it cannot be reached."""
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": dict(
            {"temperature": temperature,
             "responseMimeType": "application/json"},   # ask for JSON so the answer can be parsed
            **({} if thinking == "default" else {"thinkingConfig": {"thinkingBudget": int(thinking)}})),
    }).encode()
    url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model
    req = urllib.request.Request(url, data=body,
                                 headers={"x-goog-api-key": key, "content-type": "application/json"})
    for _ in range(6):
        # Quota hit / Busy / Error
        try:
            reply = json.load(urllib.request.urlopen(req, timeout=90))
            return "".join(p.get("text", "") for p in reply["candidates"][0]["content"]["parts"])
        except urllib.error.HTTPError as e:
            msg = e.read().decode()
            if e.code == 429 and "per day" in msg.lower():
                print("  daily quota for %s used up" % model, flush=True)       
                return None
            if e.code not in (429, 503):
                sys.exit("HTTP %d %s" % (e.code, msg[:300]))
            print("  Gemini busy (HTTP %d), waiting 30 s" % e.code, flush=True)  
            time.sleep(30)
        except Exception as e:
            print("  LLM call failed (%s), retrying" % type(e).__name__, flush=True)
            time.sleep(5)
    return None


# --- Start ---------------------------------------------------------------------

cur = open(start).read()          # the current smallest file that still shows the bug
size0 = nbytes(cur)
tok0 = tokens(cur)
assert bug(start), "start file does not show the bug"

t0 = time.time()
log = []                          # every step, written to log.json
history = []                      # (edit, result) pairs, shown to the LLM each round
calls = 0
fails = 0


def record(**entry):
    entry.update(secs=round(time.time() - t0, 1), bytes=nbytes(cur), tokens=tokens(cur))
    print(json.dumps(entry), flush=True)
    log.append(entry)
    json.dump(log, open(os.path.join(out, "log.json"), "w"), indent=2)


print("run folder:", out, flush=True)
record(round=0, event="start", model=model, start=start, temperature=temperature, thinking=thinking,
       rounds=rounds, patience=patience)

# --- Main loop: one LLM call / round ---------------------------------------------

for i in range(1, rounds + 1):
    # 1. Build the prompt: the bug test, the current file, and every earlier edit with its result.
    past = "\n".join("- replace %s with %s: %s" % (json.dumps(e["find"]), json.dumps(e["replace"]), r)
                     for e, r in history[-20:]) or "(none yet)"
    prompt = (
        "The SMT-LIB file below makes a solver fail. This shell script decides whether a file still "
        "shows the failure (exit code 0 means yes):\n```bash\n%s```\n"
        "Current file:\n```smt2\n%s```\n"
        "Earlier edits and what happened:\n%s\n\n"
        "Propose up to 5 small, independent edits that make the file smaller but keep the failure. "
        "Size is counted in tokens (brackets, symbols, numbers, strings), so removing spaces does not count. "
        "Each edit replaces one exact piece of text that occurs exactly once in the current file with "
        "text that has fewer tokens. Avoid edits like the ones that lost the failure before. "
        'Answer with a JSON list: [{"find": "...", "replace": "..."}]'
    ) % (open(test).read(), cur, past)

    # 2. Ask the LLM. It only returns text; it never touches files or runs the solver.
    print("round %d: asking %s about a %d B file..." % (i, model, nbytes(cur)), flush=True)
    answer = ask(prompt)
    if answer is None:
        break
    calls += 1
    try:
        edits = json.loads(answer)
    except Exception:
        edits = []
    if isinstance(edits, dict):
        edits = [edits]

    # 3. Try each proposed edit on its own: plain find-and-replace, then the bug test decides.
    kept = 0
    for e in edits[:5]:
        if not isinstance(e, dict) or "find" not in e or "replace" not in e:
            continue
        e = {"find": str(e["find"]), "replace": str(e["replace"])}
        if cur.count(e["find"]) != 1:
            result = "text not found exactly once"
        else:
            candidate = cur.replace(e["find"], e["replace"], 1)
            if tokens(candidate) >= tokens(cur):
                result = "not smaller"
            else:
                open(candidate_file, "w").write(candidate)
                if bug(candidate_file):
                    cur = candidate               # keep edit ---> this is now the file to improve on
                    kept += 1
                    result = "kept"
                else:
                    result = "failure lost"
        history.append((e, result))
        record(round=i, edit=e, result=result)

    # 4. Stop early if several rounds in a row kept nothing.
    fails = 0 if kept else fails + 1
    if fails >= patience:
        break

# --- Results ---------------------------------------------------------------------

if os.path.exists(candidate_file):
    os.remove(candidate_file)
open(os.path.join(out, "best.smt2"), "w").write(normalise(cur))   # saved in ddSMT's layout
json.dump([{"find": e["find"], "replace": e["replace"], "result": r} for e, r in history],
          open(os.path.join(out, "edits.json"), "w"), indent=2)

# The same edits as a .md
md = ["# Edits proposed by %s for %s\n" % (model, os.path.basename(case))]
for k, (e, r) in enumerate(history, 1):
    md.append("## %d. %s\n\nfind:\n```lisp\n%s\n```\nreplace with:\n```lisp\n%s\n```\n" % (k, r, e["find"], e["replace"] or "(nothing)"))
open(os.path.join(out, "edits.md"), "w").write("\n".join(md))

count = lambda name: sum(1 for _, r in history if r == name)
print("SUMMARY %s %s: %d -> %d tokens (%d -> %d B), %d LLM calls, %d edits: %d kept, %d failure lost, %d other" % (
    os.path.basename(case), model, tok0, tokens(cur), size0, nbytes(cur), calls, len(history),
    count("kept"), count("failure lost"), len(history) - count("kept") - count("failure lost")), flush=True)
