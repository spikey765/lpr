# cvc4-regress1 (set aside)

Source of input.smt2 (265,582 B): ddSMT 2.0 paper artifact (inputs/cvc4-regress1.smt2); it is the file
regress2/bv/opStructure_MBA_6.scrambled.min.smt2 from cvc4's own regression tests.

Bug test (test.sh): cvc4 build 3b50dfe, --preprocess-only. Failure: assertion r2.d_node == response.d_node.

ddsmt_best.smt2 (248,488 B): NOT made by ddSMT. It is the output of ddsexpr, another reducer in the paper's
artifact (out_ae/ddsexpr), the smallest any artifact reducer reached. ddSMT itself stalls near 265 KB.
Earlier (10 Nov, file not kept): dropping unused declarations from it gave 222,499 B, then 30 min of ddSMT 222,388 B.
