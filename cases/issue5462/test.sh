#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-83a502c" --check-models "$1" 2>&1 | grep -q "ERRORS SATISFYING"
