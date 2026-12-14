# cast-case10

Source of input.smt2 (2,039 B): CAST's own triage. CAST fuzzed cvc5, found this crash, and its triage
job ran C-Reduce for 60 min (C-Reduce got to 1,701 B). File: data/cast-triage-cases/10_cvc5_proj-issue777-open-eqproof-fVEZu/original.smt2.

Bug test (test.sh): cvc5 at commit 2b4d102, the build CAST's triage used (named in that folder's triage_job.log). 
Built from source on 10 Nov (configure.sh unrestricted --auto-download), copied to bin/cvc5-2b4d102/.
Options --check-models --check-proofs --strings-exp -q. Failure: "Fatal failure" in ProofNodeManager::mkScope;
the test matches the function name so a different crash does not count.

## reducer runs
ddsmt_best.smt2 (406 B): ddSMT 2.0.6 with string mutators (--strings). 
- All 3 strategies stop by themselves: hybrid 406 B, ddmin 406 B, hierarchical 445 B (10 Nov). 
- Re-made in this repo on 15 Nov with scripts/ddsmt_best.sh: 2,039 -> 406 B, finished in 114 s.

## llm runs
LLM runs (runs/):
- gemini-2.5-flash_wholefile: LLM asked to rewrite the whole file. Nothing kept.
- gemini-2.5-flash_edits (15 Nov): find-and-replace edits. 406 -> 309 B, 7 of 20 edits kept (see edits.json).
