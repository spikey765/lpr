# Edits proposed by gemini-2.5-flash for btor3-bug-8222-10721

## 1. failure lost

find:
```lisp
(bvcomp (_ bv0 3) (ite (= (_ bv1 1) ((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))) (_ bv1 3) (_ bv0 3)))
```
replace with:
```lisp
(_ bv0 1)
```

## 2. failure lost

find:
```lisp
((_ extract 13 13) (ite (= (_ bv1 1) (select (store a (_ bv0 4) (select a (_ bv0 4))) ((_ zero_extend 2) v))) (concat (bvnot (_ bv0 13)) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 13))))
```
replace with:
```lisp
(_ bv0 1)
```

## 3. failure lost

find:
```lisp
(select a (concat (_ bv1 1) (bvnot (_ bv0 3))))
```
replace with:
```lisp
(_ bv0 1)
```

## 4. failure lost

find:
```lisp
(select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4))))
```
replace with:
```lisp
(_ bv0 1)
```

## 5. failure lost

find:
```lisp
(bvnot (bvand (select a (concat (_ bv1 1) (bvnot (_ bv0 3)))) (bvnot (select (store a (_ bv0 4) (_ bv0 1)) (concat (bvnot (_ bv0 3)) (select a (_ bv0 4)))))))
```
replace with:
```lisp
(_ bv0 1)
```
