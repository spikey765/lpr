# issue5462

Source of input.smt2 (2,026 B): ddSMT 2.0 paper artifact (inputs/issue5462.smt2), originally cvc4 GitHub issue 5462.

Bug test (test.sh): cvc4 build 83a502c from the artifact, option --check-models. Failure: "ERRORS SATISFYING"
(cvc4 answers sat but its own model check finds the model wrong).

ddsmt_best.smt2 (884 B): scripts/ddsmt_best.sh on 15 Nov. hybrid: 2,026 -> 1,546 -> 1,025 -> 884 B over
three time-limited calls, then a fourth call finished at 884 B. ddmin from 884 B: finished, no change.

LLM runs (runs/): gemini-2.5-flash_wholefile (nothing kept); gemini-3.5-flash_edits (nothing kept).
