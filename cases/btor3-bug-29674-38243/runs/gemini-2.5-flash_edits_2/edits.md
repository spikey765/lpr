# Edits proposed by gemini-2.5-flash for btor3-bug-29674-38243

## 1. kept

find:
```lisp
(ite false (_ bv0 5) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (concat (_ bv1 4) (_ bv0 1))))
```
replace with:
```lisp
(bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (concat (_ bv1 4) (_ bv0 1)))
```

## 2. kept

find:
```lisp
(concat (_ bv1 4) (_ bv0 1))
```
replace with:
```lisp
(_ bv2 5)
```

## 3. text not found exactly once

find:
```lisp
(bvand (bvnot (ite (bvult (_ bv0 4) ((_ extract 3 0) (ite false (_ bv0 5) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (concat (_ bv1 4) (_ bv0 1)))))) (_ bv1 1) (_ bv0 1))) (bvnot ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) ((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))))))
```
replace with:
```lisp
(bvnot (bvor (ite (bvult (_ bv0 4) ((_ extract 3 0) (ite false (_ bv0 5) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (concat (_ bv1 4) (_ bv0 1)))))) (_ bv1 1) (_ bv0 1))) ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) ((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))))))
```

## 4. failure lost

find:
```lisp
(bvnot (_ bv0 8))
```
replace with:
```lisp
(_ bvallones 8)
```

## 5. failure lost

find:
```lisp
(bvnot (_ bv0 9))
```
replace with:
```lisp
(_ bvallones 9)
```

## 6. failure lost

find:
```lisp
(bvand (bvnot (ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (_ bv2 5)))) (_ bv1 1) (_ bv0 1))) (bvnot ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) ((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))))))
```
replace with:
```lisp
(bvnot (bvor (ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (_ bv2 5)))) (_ bv1 1) (_ bv0 1))) ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) ((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))))))
```

## 7. not smaller

find:
```lisp
(bvcomp (ite (bvult (concat (bvnot (_ bv0 8)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (bvnot (_ bv0 9))) (_ bv1 1) (_ bv0 1)) (bvand (bvnot (ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (_ bv2 5)))) (_ bv1 1) (_ bv0 1))) (bvnot ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) ((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))))))))
```
replace with:
```lisp
(= (ite (bvult (concat (bvnot (_ bv0 8)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (bvnot (_ bv0 9))) (_ bv1 1) (_ bv0 1)) (bvand (bvnot (ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4)) (_ bv2 5)))) (_ bv1 1) (_ bv0 1))) (bvnot ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) ((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))))))))
```

## 8. failure lost

find:
```lisp
(ite (bvult (_ bv1 5) ((_ zero_extend 4) (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))))) (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(_ bv0 1)
```

## 9. failure lost

find:
```lisp
(concat (bvnot (_ bv0 8)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))
```
replace with:
```lisp
(concat (bvnot (_ bv0 8)) (select a (_ bv1 4)))
```

## 10. kept

find:
```lisp
(concat (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))) (_ bv0 4))
```
replace with:
```lisp
(concat (select a (_ bv1 4)) (_ bv0 4))
```

## 11. failure lost

find:
```lisp
(select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))
```
replace with:
```lisp
(select a (_ bv1 4))
```

## 12. failure lost

find:
```lisp
(bvnot (_ bv0 4))
```
replace with:
```lisp
(_ bvallones 4)
```

## 13. failure lost

find:
```lisp
((_ extract 3 0) (bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5)))
```
replace with:
```lisp
(_ bv0 4)
```

## 14. text not found exactly once

find:
```lisp
(ite (bvult (_ bv0 4) (_ bv0 4)) (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(_ bv0 1)
```

## 15. text not found exactly once

find:
```lisp
(bvnot (_ bv0 1))
```
replace with:
```lisp
(_ bv1 1)
```

## 16. kept

find:
```lisp
(bvnot (ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5)))) (_ bv1 1) (_ bv0 1)))
```
replace with:
```lisp
(ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5)))) (_ bv0 1) (_ bv1 1))
```

## 17. failure lost

find:
```lisp
(select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))
```
replace with:
```lisp
(select a (_ bv1 4))
```

## 18. failure lost

find:
```lisp
(= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))
```
replace with:
```lisp
(= (_ bv1 1) (select a (_ bv1 4)))
```

## 19. kept

find:
```lisp
(concat (bvnot (_ bv0 4)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))
```
replace with:
```lisp
(concat (bvnot (_ bv0 4)) (select a (_ bv1 4)))
```

## 20. kept

find:
```lisp
((_ zero_extend 4) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))
```
replace with:
```lisp
((_ zero_extend 4) (select a (_ bv1 4)))
```

## 21. text not found exactly once

find:
```lisp
(ite (bvult (_ bv1 5) ((_ zero_extend 4) (select a (_ bv1 4)))) (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(_ bv0 1)
```

## 22. failure lost

find:
```lisp
(ite (bvult (_ bv1 5) ((_ zero_extend 4) (select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))))) (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(_ bv0 1)
```

## 23. failure lost

find:
```lisp
(ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5)))) (_ bv0 1) (_ bv1 1))
```
replace with:
```lisp
(_ bv0 1)
```

## 24. failure lost

find:
```lisp
(bvnot ((_ extract 4 4) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (concat (bvnot (_ bv0 4)) (select a (_ bv1 4))) ((_ zero_extend 4) (select a (_ bv1 4)))))))
```
replace with:
```lisp
(_ bv0 1)
```

## 25. failure lost

find:
```lisp
(ite (bvult (concat (bvnot (_ bv0 8)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))) (bvnot (_ bv0 9))) (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(_ bv0 1)
```

## 26. failure lost

find:
```lisp
(bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5))
```
replace with:
```lisp
(_ bv0 5)
```

## 27. failure lost

find:
```lisp
(select (store a (_ bv0 4) (select a (_ bv1 4))) ((_ zero_extend 3) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))))
```
replace with:
```lisp
(select a (_ bv1 4))
```

## 28. failure lost

find:
```lisp
(ite (bvult (_ bv0 4) ((_ extract 3 0) (bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5)))) (_ bv0 1) (_ bv1 1))
```
replace with:
```lisp
(bvnot (bvcomp ((_ extract 3 0) (bvudiv (concat (select a (_ bv1 4)) (_ bv0 4)) (_ bv2 5))) (_ bv0 4)))
```

## 29. failure lost

find:
```lisp
(concat (bvnot (_ bv0 8)) (select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4)))))
```
replace with:
```lisp
(concat (bvnot (_ bv0 8)) (select a (_ bv1 4)))
```

## 30. text not found exactly once

find:
```lisp
(select (store a (_ bv0 4) (_ bv0 1)) ((_ zero_extend 3) (select a (_ bv1 4))))
```
replace with:
```lisp
(select a (_ bv1 4))
```

## 31. text not found exactly once

find:
```lisp
(bvult (concat (bvnot (_ bv0 8)) (select a (_ bv1 4))) (bvnot (_ bv0 9)))
```
replace with:
```lisp
(bvnot (select a (_ bv1 4)))
```

## 32. failure lost

find:
```lisp
(bvnot (_ bv0 8))
```
replace with:
```lisp
(_ bvallones 8)
```

## 33. failure lost

find:
```lisp
(bvnot (_ bv0 9))
```
replace with:
```lisp
(_ bvallones 9)
```
