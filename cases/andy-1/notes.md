# andy-1 (set aside)

Source of input.smt2 (107,072 B): ddSMT 2.0 paper artifact (inputs/andy-1.smt2). A Boogie verification condition produced by the Move prover (smart contracts).

Bug test (test.sh): cvc4 build b212e645 (-q --full-saturate-quant --full-saturate-quant-limit=1) must answer
unknown AND z3-ref must answer unsat. The paper's own test accepted any disagreement between the two, which let
ddSMT drift to a different bug (a 149 B file where z3 says sat), so this test is stricter.

No ddsmt_best.smt2 here. Earlier numbers (9-10 Nov, files not kept): ddSMT alone 96,920 B after 33 min
(1 job) and 64,924 B after 12 min (4 jobs); hand-written Boogie rules (archive/menu_prototype) then ddSMT 36,035 B.
