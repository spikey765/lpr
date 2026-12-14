#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
a=$(timeout 20 "$B/boolector3" -rww "$1" 2>/dev/null)
[ "$a" = sat ] || exit 1
b=$(timeout 20 "$B/z3-ref" "$1" 2>/dev/null)
[ "$b" = unsat ]
