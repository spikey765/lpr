(assert (exists ((b Bool)) (and true (forall ((a Bool)) (exists ((a Bool)) (and (forall ((b Bool)) (not b)) (or b (forall ((b Bool)) (not b)))))))))
(assert (distinct true (forall ((a Bool)) (exists ((b Bool)) b))))
(check-sat)
