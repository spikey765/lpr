# LPR: LLM-aided reduction of SMT-LIB bug files

Question: on bug files where ddSMT can shrink no further, can an LLM make them smaller while keeping the bug?

## How it works

1. Each case folder holds a bug file (`input.smt2`) and a bug test (`test.sh`).
   `test.sh FILE` runs the exact buggy solver build on FILE and exits 0 if the same failure still happens.
2. `scripts/ddsmt_best.sh` runs ddSMT until it stops making progress and saves `ddsmt_best.smt2`.
3. `scripts/llm_shrink.py` starts from `ddsmt_best.smt2`. Each round it sends the file, the bug test and the
results of earlier edits to Gemini, which answers with up to 5 find-and-replace edits. 
The script applies each edit on its own and keeps it only if the file has fewer tokens (brackets, symbols, numbers, strings; whitespace does not count) and `test.sh` still passes.

## Layout

- `cases/<case>/`   input.smt2, test.sh, ddsmt_best.smt2, notes.md, and `runs/<model>_<mode>/`
                    with log.json (every step), edits.json (every edit and its result), edits.md (the same, readable) and best.smt2
- `tools/ddsmt_patched/` ddSMT 2.0.6 with fixes in `lpr.patch`: "strings" (empty-string constant, evaluating conversions of constants) and "sorts" (sort inference for applications of declared functions and datatype testers, and "replace by a child" when a sort is still unknown). A third patch, "bv", adds three mutators for rewrites the LLM found on the Boolector cases: evaluating bit-vector operations on constants, array read-over-write and bit-vector identities with one constant argument. `ddsmt_patched_v1_best.smt2` files are from the first version without the sort-inference fix; `ddsmt_patched_v2_best.smt2` files are from the version before "bv"
  Only `lpr.patch` is in git. To rebuild the patched copy once after cloning (WSL, venv active, repo root):
  `cp -r ~/lpr-venv/lib/python3*/site-packages/ddsmt tools/ddsmt_patched/ && (cd tools/ddsmt_patched && patch -p0 < lpr.patch)`
- `scripts/add_artifact_case.py` turns a file from the ddSMT artifact into a case folder (input, bug test, notes)
- `scripts/`        llm_shrink.py, ddsmt_best.sh
- `data/`           paper_ddsmt2_best.csv (ddSMT 2.0 results on all 241 artifact files), cast-triage-cases/ (CAST's 10 slow-reduction cases)
- `bin/`            the solver builds the cases need (not in git)
- `.env`            for LLM api key

## Commands (WSL terminal, from /<...>/lpr)

    LPR_MODEL=gemini-3.5-flash python3 scripts/llm_shrink.py cases/cast-case10   # defaults: start ddsmt_best.smt2, 15 rounds, stop after 5 rounds with nothing kept
    scripts/ddsmt_best.sh CASE [hybrid|ddmin|hierarchical] [SECONDS]
    DDSMT_VARIANT=patched scripts/ddsmt_best.sh CASE    # patched ddSMT, starting from plain ddSMT's result             # needs the venv (ddSMT)

## Where the data comes from

- ddSMT 2.0 paper artifact: Zenodo record 4721925, ddsmt-artifact-2021.tar.xz (md5 d66d3c321c9bb471e583c9107f953633,
  kept in C:\Users\alamt\Downloads). Gives issue5344, issue5462, issue5187, andy-1, cvc4-regress1, their cvc4/z3 builds
  in bin/, and data/paper_ddsmt2_best.csv (smallest of the paper's three ddSMT 2.0 results per input).

- CAST triage: data/cast-triage-cases/ (10 cases where C-Reduce was slow, with each triage_job.log). Gives cast-case10.
  Its cvc5 build was compiled from source at commit 2b4d102.

