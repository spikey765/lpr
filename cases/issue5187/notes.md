# issue5187

Source of input.smt2 (506 B): ddSMT 2.0 paper artifact (inputs/issue5187.smt2), originally cvc4 GitHub issue 5187.

Bug test (test.sh): cvc4 build 13cf418 from the artifact, options --strings-exp -i (incremental mode,
needs the push/pop commands). Failure: assertion d_decisionEngine->hasSatLiteral.

ddsmt_best.smt2 (244 B): scripts/ddsmt_best.sh on 15 Nov, hybrid: 506 -> 341 -> 262 -> 246 -> 244 B,
every call hit the time limit. Not a fixed point: ddSMT was still finding about 2 B per 3 minutes.

LLM runs (runs/): gemini-2.5-flash_wholefile (nothing kept); gemini-3.5-flash_edits (nothing kept).
