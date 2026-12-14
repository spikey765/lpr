(declare-fun b () (_ BitVec 1))
(declare-fun a () (Array (_ BitVec 1) (_ BitVec 1)))
(assert (= (_ bv0 1) (bvnot (bvand (select a (_ bv0 1)) (bvnot (bvor (select (store a (_ bv1 1) b) b) (select (store a b b) (_ bv0 1))))))))
(check-sat)
