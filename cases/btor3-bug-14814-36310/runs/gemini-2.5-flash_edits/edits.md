# Edits proposed by gemini-2.5-flash for btor3-bug-14814-36310

## 1. failure lost

find:
```lisp
(= (_ bv0 1) (bvnot (
```
replace with:
```lisp
(= (_ bv1 1) (
```

## 2. kept

find:
```lisp
(bvcomp (_ bv0 1) (bvnot (ite (bvult (_ bv0 14) ((_ zero_extend 13) (select a (_ bv0 1)))) (_ bv1 1) (_ bv0 1))))
```
replace with:
```lisp
(ite (bvult (_ bv0 14) ((_ zero_extend 13) (select a (_ bv0 1)))) (_ bv1 1) (_ bv0 1))
```

## 3. kept

find:
```lisp
(bvand (bvnot (select (store a (_ bv1 1) (_ bv0 1)) b)) (bvcomp (_ bv0 1) (select (store a b (_ bv0 1)) (_ bv0 1))))
```
replace with:
```lisp
(bvnot (bvor (select (store a (_ bv1 1) (_ bv0 1)) b) (select (store a b (_ bv0 1)) (_ bv0 1))))
```

## 4. failure lost

find:
```lisp
(select a (_ bv0 1))
```
replace with:
```lisp
(select a b)
```

## 5. kept

find:
```lisp
(ite (bvult (_ bv0 14) ((_ zero_extend 13) (select a (_ bv0 1)))) (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(select a (_ bv0 1))
```

## 6. kept

find:
```lisp
(store a b (_ bv0 1))
```
replace with:
```lisp
(store a b b)
```

## 7. failure lost

find:
```lisp
(bvnot (bvand (select a (_ bv0 1)) (bvnot (bvor (select (store a (_ bv1 1) (_ bv0 1)) b) (select (store a b b) (_ bv0 1)))))))
```
replace with:
```lisp
(bvor (bvnot (select a (_ bv0 1))) (select (store a (_ bv1 1) (_ bv0 1)) b) (select (store a b b) (_ bv0 1)))
```

## 8. kept

find:
```lisp
(store a (_ bv1 1) (_ bv0 1))
```
replace with:
```lisp
(store a (_ bv1 1) b)
```

## 9. failure lost

find:
```lisp
(select (store a b b) (_ bv0 1))
```
replace with:
```lisp
(select (store a b b) b)
```
