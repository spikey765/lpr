#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
LD_LIBRARY_PATH="$B/cvc5-2b4d102" timeout 30 "$B/cvc5-2b4d102/cvc5" --check-models --check-proofs --strings-exp -q "$1" 2>&1 | grep -q "ProofNodeManager::mkScope"
