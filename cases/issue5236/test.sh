#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-e6c9674"  "$1" 2>&1 | grep -qF -- 'CVC4 suffered a segfault'
