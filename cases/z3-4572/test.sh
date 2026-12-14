#!/bin/bash
B=${LPR_BIN:-/mnt/c/Users/alamt/lpr/bin}; [ -d "$B" ] || B=$HOME/mnt/lpr/bin
timeout 30 "$B/z3-ad55a1f"  "$1" >/dev/null 2>&1
[ $? -eq 139 ]
