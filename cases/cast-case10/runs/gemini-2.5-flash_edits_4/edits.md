# Edits proposed by gemini-2.5-flash for cast-case10

## 1. failure lost

find:
```lisp
(abs (str.len a))
```
replace with:
```lisp
(str.len a)
```

## 2. failure lost

find:
```lisp
(str.from_int (str.len (str.substr a 0 1)))
```
replace with:
```lisp
(str.from_int 0)
```

## 3. failure lost

find:
```lisp
(str.replace (str.from_int 0) (str.from_int (str.len b)) (str.from_int (str.len a)))
```
replace with:
```lisp
(str.from_int 0)
```

## 4. failure lost

find:
```lisp
(str.replace (str.from_int (str.len b)) (str.from_int 0) "")
```
replace with:
```lisp
(str.from_int 0)
```

## 5. failure lost

find:
```lisp
(str.len (str.substr a 0 1))
```
replace with:
```lisp
1
```

## 6. kept

find:
```lisp
(declare-fun a () String)
```
replace with:
```lisp
(declare-const a String)
```

## 7. kept

find:
```lisp
(declare-fun b () String)
```
replace with:
```lisp
(declare-const b String)
```

## 8. failure lost

find:
```lisp
(str.replace (str.from_int 0) (str.from_int (str.len b)) (str.from_int (str.len a)))
```
replace with:
```lisp
(str.from_int (str.len a))
```

## 9. failure lost

find:
```lisp
(str.replace (str.from_int (str.len b)) (str.from_int 0) "")
```
replace with:
```lisp
""
```

## 10. kept

find:
```lisp
(str.replace (str.from_int 0) (str.from_int (str.len b)) (str.from_int (str.len a)))
```
replace with:
```lisp
(str.replace "0" (str.from_int (str.len b)) (str.from_int (str.len a)))
```

## 11. kept

find:
```lisp
(str.replace (str.from_int (str.len b)) (str.from_int 0) "")
```
replace with:
```lisp
(str.replace (str.from_int (str.len b)) "0" "")
```

## 12. kept

find:
```lisp
(str.replace (str.from_int 0) (str.from_int (str.len (str.substr a 0 1))) "")
```
replace with:
```lisp
(str.replace "0" (str.from_int (str.len (str.substr a 0 1))) "")
```

## 13. text not found exactly once

find:
```lisp
(str.replace (str.from_int 0) (str.replace (str.from_int (str.len b)) (str.from_int 0) "") (str.replace (str.from_int (abs (str.len a))) (str.from_int (str.len b)) (str.replace (str.from_int 0) (str.from_int (str.len b)) (str.from_int (str.len a)))))
```
replace with:
```lisp
(str.replace "0" (str.replace (str.from_int (str.len b)) (str.from_int 0) "") (str.replace (str.from_int (abs (str.len a))) (str.from_int (str.len b)) (str.replace (str.from_int 0) (str.from_int (str.len b)) (str.from_int (str.len a)))))
```

## 14. kept

find:
```lisp
(str.from_int 0)
```
replace with:
```lisp
"0"
```

## 15. kept

find:
```lisp
(str.replace "0" (str.from_int (str.len (str.substr a 0 1))) "")
```
replace with:
```lisp
(ite (= a "") "" "0")
```

## 16. not smaller

find:
```lisp
(str.replace "0" (str.from_int (str.len b)) (str.from_int (str.len a)))
```
replace with:
```lisp
(ite (= (str.len b) 0) (str.from_int (str.len a)) "0")
```
