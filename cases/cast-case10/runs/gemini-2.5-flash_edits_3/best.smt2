(declare-const a String)
(declare-const b String)
(assert (= (str.replace "0" (str.from_int (str.len (str.at a 0))) "") (str.replace "0" (str.replace (str.from_int (str.len b)) "0" "") (str.replace (str.from_int (abs (str.len a))) (str.from_int (str.len b)) (str.replace "0" (str.from_int (str.len b)) (str.from_int (str.len a)))))))
(check-sat)
