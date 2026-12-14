#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/cvc4-3b50dfe" --preprocess-only "$1" 2>&1 | grep -q "r2.d_node == response.d_node"
