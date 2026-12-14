"""Add bug files from the ddSMT 2.0 artifact as case folders.

Usage (repo root):  python3 scripts/add_artifact_case.py ARTIFACT_DIR NAME [NAME ...]
ARTIFACT_DIR is the folder holding database.json, inputs/ and bin/. NAME is a file in inputs/, e.g. issue5384.smt2.

For each NAME this copies the input to cases/<name>/input.smt2, copies the solver build it needs into bin/,
writes a bug test (test.sh) that checks for the same failure, writes notes.md, and checks that the test
passes on the input. The test is strict: crashes are matched on their error text or exit code, wrong
answers on the exact answers of the buggy solver and of z3-ref.
"""

import json
import os
import shlex
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(ROOT, "bin")
art = os.path.abspath(sys.argv[1])
db = json.load(open(os.path.join(art, "database.json")))


def binary_name(entry):
    """The solver build a database entry asks for, e.g. cvc4-83a502c or boolector3."""
    name = entry.get("binary")
    for k, v in entry.items():
        if k.endswith("-commit"):
            name = k[: -len("-commit")] + "-" + v
    return name


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout.strip(), r.stderr
    except subprocess.TimeoutExpired:
        return None, "timeout", ""


HEADER = '#!/bin/bash\nB=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin\n'

for name in sys.argv[2:]:
    entry = db[name]
    case = os.path.join(ROOT, "cases", os.path.splitext(name)[0])
    if os.path.exists(case):
        print("skip (exists):", name)
        continue
    solver = binary_name(entry)
    for b in [solver] + (["z3-ref"] if entry["match"].startswith("incorrect") else []):
        if not os.path.exists(os.path.join(BIN, b)):
            shutil.copy2(os.path.join(art, "bin", b), os.path.join(BIN, b))
    os.makedirs(case)
    inp = os.path.join(case, "input.smt2")
    shutil.copy2(os.path.join(art, "inputs", name), inp)

    args = " ".join(shlex.quote(a) for a in entry.get("args", []))
    call = '"$B/%s" %s "$1"' % (solver, args)
    m = entry["match"]
    if m in ("stderr", "stdout"):
        # crash or error message: the same text must appear in the output
        text = shlex.quote(entry[m])
        body = 'timeout 30 %s 2>&1 | grep -qF -- %s\n' % (call, text)
    elif m == "exitcode":
        # crash with no message: the same exit code (e.g. 139 for a segfault)
        rc, _, _ = run([os.path.join(BIN, solver)] + entry.get("args", []) + [inp])
        code = 128 - rc if rc is not None and rc < 0 else rc
        body = 'timeout 30 %s >/dev/null 2>&1\n[ $? -eq %d ]\n' % (call, code)
    else:
        # wrong answer: the buggy solver and z3-ref must give exactly their original answers
        _, a, _ = run([os.path.join(BIN, solver)] + entry.get("args", []) + [inp])
        _, b, _ = run([os.path.join(BIN, "z3-ref"), inp])
        body = ('a=$(timeout 20 %s 2>/dev/null)\n[ "$a" = %s ] || exit 1\n'
                'b=$(timeout 20 "$B/z3-ref" "$1" 2>/dev/null)\n[ "$b" = %s ]\n') % (call, shlex.quote(a), shlex.quote(b))
    test = os.path.join(case, "test.sh")
    open(test, "w").write(HEADER + body)
    os.chmod(test, 0o755)

    open(os.path.join(case, "notes.md"), "w").write(
        "# %s\n\nSource of input.smt2 (%d B): ddSMT 2.0 paper artifact (inputs/%s).\n\n"
        "Bug test (test.sh): %s %s, match type '%s' in the artifact's database.json.\n\n"
        "ddsmt_best.smt2: TODO (scripts/ddsmt_best.sh)\n" % (
            os.path.splitext(name)[0], os.path.getsize(inp), name, solver, " ".join(entry.get("args", [])), m))

    ok = subprocess.run([test, inp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    print("%-32s %-16s %-10s %s" % (name, solver, m, "bug reproduces" if ok else "BUG DOES NOT REPRODUCE"))
