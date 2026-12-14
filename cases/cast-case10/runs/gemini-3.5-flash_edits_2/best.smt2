(declare-fun a () String)
(declare-fun b () String)
(assert (= (str.replace (str.from_int 0) (str.from_int (str.len (str.substr a 0 1))) "") (str.replace (str.from_int 0) (str.replace (str.from_int (str.len b)) (str.from_int 0) "") (str.replace (str.from_int (abs (str.len a))) (str.from_int (str.len b)) (str.replace (str.from_int 0) (str.from_int (str.len b)) (str.from_int (str.len a)))))))
(check-sat)
