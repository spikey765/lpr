# Edits proposed by gemini-2.5-flash for btor3-bug-8222-10721

## 1. failure lost

find:
```lisp
(concat (select a (_ bv0 4)) (_ bv0 13))
```
replace with:
```lisp
(_ bv0 17)
```

## 2. failure lost

find:
```lisp
(concat (bvnot (_ bv0 13)) (select a (_ bv0 4)))
```
replace with:
```lisp
(_ bv0 17)
```

## 3. failure lost

find:
```lisp
(concat (select a (_ bv0 4)) (_ bv0 2))
```
replace with:
```lisp
(_ bv0 6)
```

## 4. failure lost

find:
```lisp
(bvnot (bvcomp (_ bv0 3) (ite (= (_ bv1 1) ((_ extract 2 2) (ite (= (_ bv1 1) (select a (_ bv1 4))) ((_ zero_extend 2) (select a (_ bv0 4))) (concat (select a (_ bv0 4)) (_ bv0 2))))) (_ bv1 3) (_ bv0 3))))
```
replace with:
```lisp
(_ bv0 1)
```

## 5. failure lost

find:
```lisp
(select a (concat (_ bv1 1) (bvnot (_ bv0 3))))
```
replace with:
```lisp
(_ bv0 1)
```

## 6. failure lost

find:
```lisp
(store a (_ bv0 4) (select a (_ bv0 4)))
```
replace with:
```lisp
a
```
