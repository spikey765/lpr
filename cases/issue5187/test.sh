#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-13cf418" --strings-exp -i "$1" 2>&1 | grep -q "d_decisionEngine->hasSatLiteral"
