(declare-fun v () (_ BitVec 2))
(declare-fun a () (Array (_ BitVec 4) (_ BitVec 1)))
(assert (not (= (_ bv0 1) (bvand (bvnot (bvcomp (_ bv0 3) (ite (= (_ bv1 1) ((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))) (_ bv1 3) (_ bv0 3)))) (bvnot (bvand ((_ extract 13 13) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))) (concat (bvnot (_ bv0 13)) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 13)))) (bvnot (bvand (select a (concat (_ bv1 1) (bvnot (_ bv0 3)))) (bvnot (select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4)))))))))))))
(check-sat)
