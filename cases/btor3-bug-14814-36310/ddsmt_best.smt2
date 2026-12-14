(declare-fun b () (_ BitVec 1))
(declare-fun a () (Array (_ BitVec 1) (_ BitVec 1)))
(assert (= (_ bv0 1) (bvnot (bvand (bvcomp (_ bv0 1) (bvnot (ite (bvult (_ bv0 14) ((_ zero_extend 13) (select a (_ bv0 1)))) (_ bv1 1) (_ bv0 1)))) (bvand (bvnot (select (store a (_ bv1 1) (_ bv0 1)) b)) (bvcomp (_ bv0 1) (select (store a b (_ bv0 1)) (_ bv0 1))))))))
(check-sat)
