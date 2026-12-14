(declare-const x (_ FloatingPoint 8 24))
(assert (distinct (not (fp.isNaN x)) (fp.geq (fp.add roundTowardNegative x ((_ to_fp 8 24) (_ bv1 32))) (fp.add roundTowardPositive x ((_ to_fp 8 24) (_ bv1 32))))))
(check-sat)
