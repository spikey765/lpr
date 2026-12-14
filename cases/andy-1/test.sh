#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
a=$(timeout 20 "$B/cvc4-b212e645" -q --full-saturate-quant --full-saturate-quant-limit=1 "$1" 2>/dev/null)
[ "$a" = unknown ] || exit 1
b=$(timeout 20 "$B/z3-ref" "$1" 2>/dev/null)
[ "$b" = unsat ]
