#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-2b504cd" --check-models "$1" 2>&1 | grep -qF -- 'Output should be justified'
