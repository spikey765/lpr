#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-116114d" -i --strings-exp --check-models "$1" 2>&1 | grep -qF -- d_state.isInConflict
