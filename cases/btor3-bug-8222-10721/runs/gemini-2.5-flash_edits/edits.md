# Edits proposed by gemini-2.5-flash for btor3-bug-8222-10721

## 1. failure lost

find:
```lisp
(= (_ bv1 1) (select a (_ bv1 4)))
```
replace with:
```lisp
(select a (_ bv1 4))
```

## 2. failure lost

find:
```lisp
(= (_ bv1 1) ((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2)))))
```
replace with:
```lisp
((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))
```

## 3. failure lost

find:
```lisp
(select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))
```
replace with:
```lisp
(select a ((_ zero_extend 2) v))
```

## 4. not smaller

find:
```lisp
(bvnot (bvcomp (_ bv0 3) (ite (= (_ bv1 1) ((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))) (_ bv1 3) (_ bv0 3))))
```
replace with:
```lisp
(not (bvcomp (_ bv0 3) (ite (= (_ bv1 1) ((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))) (_ bv1 3) (_ bv0 3))))
```

## 5. not smaller

find:
```lisp
(bvnot (bvand ((_ extract 13 13) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))) (concat (bvnot (_ bv0 13)) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 13)))) (bvnot (bvand (select a (concat (_ bv1 1) (bvnot (_ bv0 3)))) (bvnot (select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4)))))))))
```
replace with:
```lisp
(not (bvand ((_ extract 13 13) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))) (concat (bvnot (_ bv0 13)) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 13)))) (bvnot (bvand (select a (concat (_ bv1 1) (bvnot (_ bv0 3)))) (bvnot (select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4)))))))))
```

## 6. kept

find:
```lisp
(bvnot (_ bv0 13))
```
replace with:
```lisp
(_ bv8191 13)
```

## 7. kept

find:
```lisp
(concat (_ bv1 1) (bvnot (_ bv0 3)))
```
replace with:
```lisp
(_ bv15 4)
```

## 8. failure lost

find:
```lisp
((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))
```
replace with:
```lisp
(ite (= (_ bv1 1) (select a (_ bv1 4))) (_ bv0 1) (select a (_ bv0 4)))
```

## 9. text not found exactly once

find:
```lisp
(bvnot (bvand ((_ extract 13 13) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))) (concat (bvnot (_ bv0 13)) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 13)))) (bvnot (bvand (select a (concat (_ bv1 1) (bvnot (_ bv0 3)))) (bvnot (select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4)))))))))
```
replace with:
```lisp
(bvor (bvnot ((_ extract 13 13) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))) (concat (bvnot (_ bv0 13)) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 13))))) (bvand (select a (concat (_ bv1 1) (bvnot (_ bv0 3)))) (bvnot (select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4))))))))
```

## 10. failure lost

find:
```lisp
(select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4))))
```
replace with:
```lisp
(select a (concat (bvnot (_ bv0 3)) (select a (_ bv0 4))))
```
