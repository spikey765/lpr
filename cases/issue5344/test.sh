#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-0a4ee1a" "$1" 2>&1 | grep -q "d_equalityEngine->hasTerm"
