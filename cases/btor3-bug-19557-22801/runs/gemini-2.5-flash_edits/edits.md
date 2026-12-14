# Edits proposed by gemini-2.5-flash for btor3-bug-19557-22801

## 1. kept

find:
```lisp
(bvand (_ bv1 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4)))
```
replace with:
```lisp
(select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))
```

## 2. text not found exactly once

find:
```lisp
(bvcomp (_ bv0 1) (bvand (_ bv1 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))
```
replace with:
```lisp
(bvnot (bvand (_ bv1 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))
```

## 3. failure lost

find:
```lisp
(bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))
```
replace with:
```lisp
(bvnot (select a (_ bv0 4)))
```

## 4. failure lost

find:
```lisp
(bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4)))))))
```
replace with:
```lisp
(select a (_ bv0 4))
```

## 5. text not found exactly once

find:
```lisp
(not (= (_ bv0 1) (bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvcomp (_ bv0 1) (bvand (_ bv1 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))))))
```
replace with:
```lisp
(bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvcomp (_ bv0 1) (bvand (_ bv1 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))))
```

## 6. failure lost

find:
```lisp
(not (= (_ bv0 1) (bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvcomp (_ bv0 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4)))))))
```
replace with:
```lisp
(bvnot (bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvcomp (_ bv0 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))))
```

## 7. kept

find:
```lisp
(bvcomp (_ bv0 1) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))
```
replace with:
```lisp
(bvnot (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))
```

## 8. failure lost

find:
```lisp
(not (= (_ bv0 1) (bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvnot (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4)))))))
```
replace with:
```lisp
(bvand (bvnot (bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))) (bvnot (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4))))))
```

## 9. failure lost

find:
```lisp
(select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4)))
```
replace with:
```lisp
(ite (= (select a (_ bv0 4)) (_ bv0 1)) (select a (_ bv1 4)) (_ bv1 1))
```

## 10. kept

find:
```lisp
(bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4)))))
```
replace with:
```lisp
(bvneg ((_ zero_extend 6) (select a (_ bv0 4))))
```

## 11. failure lost

find:
```lisp
(bvnot (bvcomp (_ bv0 7) (bvneg ((_ zero_extend 6) (select a (_ bv0 4))))))
```
replace with:
```lisp
(select a (_ bv0 4))
```

## 12. failure lost

find:
```lisp
(= (_ bv0 1) (bvand (bvnot (bvcomp (_ bv0 7) (bvneg ((_ zero_extend 6) (select a (_ bv0 4)))))) (bvnot (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))) (_ bv0 4)))))))
```
replace with:
```lisp
(= false (bvand (bvnot (bvcomp (_ bv0 7) (bvneg ((_ zero_extend 6) (select a (_ bv0 4)))))) (bvnot (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) false) (_ bv1 4))) (_ bv0 4)))))))
```

## 13. failure lost

find:
```lisp
(select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))
```
replace with:
```lisp
(select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) false) (_ bv1 4))
```

## 14. failure lost

find:
```lisp
(bvneg ((_ zero_extend 6) (select a (_ bv0 4))))
```
replace with:
```lisp
(_ bv127 7)
```

## 15. failure lost

find:
```lisp
(select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4))
```
replace with:
```lisp
(_ bv0 1)
```

## 16. text not found exactly once

find:
```lisp
((_ zero_extend 3) (select a (_ bv0 4)))
```
replace with:
```lisp
(_ bv1 4)
```

## 17. text not found exactly once

find:
```lisp
(select (store (store a (_ bv0 4) (_ bv1 1)) (_ bv1 4) (_ bv0 1)) (_ bv0 4))
```
replace with:
```lisp
(_ bv1 1)
```

## 18. text not found exactly once

find:
```lisp
(bvnot (bvcomp (_ bv0 7) (_ bv127 7)))
```
replace with:
```lisp
(_ bv1 1)
```
