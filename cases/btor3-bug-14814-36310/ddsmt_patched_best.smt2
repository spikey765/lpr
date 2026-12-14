(declare-fun b () (_ BitVec 1))
(declare-fun a () (Array (_ BitVec 1) (_ BitVec 1)))
(assert (= (_ bv0 1) (bvnot (bvand (ite (bvult (_ bv0 14) ((_ zero_extend 13) (select a (_ bv0 1)))) (_ bv1 1) (_ bv0 1)) (bvand (bvnot (select (store a (_ bv1 1) (_ bv0 1)) b)) (bvnot (select (store a b (_ bv0 1)) (_ bv0 1))))))))
(check-sat)
