(declare-fun a () (Array (_ BitVec 4) (_ BitVec 1)))
(assert (not (= (_ bv0 1) (bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvcomp (_ bv0 1) (bvand (_ bv1 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))))))
(check-sat)
