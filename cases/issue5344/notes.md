# issue5344

Source of input.smt2 (1,040 B): ddSMT 2.0 paper artifact (Zenodo record 4721925, inputs/issue5344.smt2),
originally cvc4 GitHub issue 5344. The artifact's database.json gives the solver build and failure text.

Bug test (test.sh): cvc4 build 0a4ee1a from the artifact's bin/. Failure: assertion d_equalityEngine->hasTerm.

ddsmt_best.smt2 (779 B): scripts/ddsmt_best.sh on 15 Nov. hybrid: 1,040 -> 807 B (time limit), then
807 -> 779 B (finished). ddmin from 779 B: finished, no change. hierarchical: 80 s, no change.

LLM runs (runs/): gemini-2.5-flash_wholefile (nothing kept); gemini-3.5-flash_edits (779 -> 732 B, 3 kept).
