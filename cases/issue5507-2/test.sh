#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-36af095" -i "$1" 2>&1 | grep -qF -- isComparableTo
