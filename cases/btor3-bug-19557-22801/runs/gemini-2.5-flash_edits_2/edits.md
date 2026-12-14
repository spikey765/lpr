# Edits proposed by gemini-2.5-flash for btor3-bug-19557-22801

## 1. failure lost

find:
```lisp
(bvcomp (_ bv0 7) (bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4))))))
```
replace with:
```lisp
(_ bv0 7)
```

## 2. text not found exactly once

find:
```lisp
((_ zero_extend 3) (select a (_ bv0 4)))
```
replace with:
```lisp
(_ bv0 7)
```

## 3. failure lost

find:
```lisp
(store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (select (store (store a (_ bv0 4) (_ bv1 1)) ((_ zero_extend 3) (select a (_ bv0 4))) (_ bv0 1)) (_ bv1 4)))
```
replace with:
```lisp
a
```

## 4. not smaller

find:
```lisp
(_ bv0 7)
```
replace with:
```lisp
(_ bv0 1)
```

## 5. not smaller

find:
```lisp
(_ bv1 7)
```
replace with:
```lisp
(_ bv1 1)
```

## 6. failure lost

find:
```lisp
(bvnot ((_ zero_extend 6) (select a (_ bv0 4))))
```
replace with:
```lisp
(_ bv0 7)
```

## 7. text not found exactly once

find:
```lisp
(_ bvadd (_ bv1 7) (bvnot ((_ zero_extend 6) (select a (_ bv0 4)))))
```
replace with:
```lisp
(_ bv0 7)
```
