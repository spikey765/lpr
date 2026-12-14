#!/bin/bash
# For each case: run plain ddSMT until it stops by itself, then patched ddSMT from that result.
# Usage (repo root, venv active):  scripts/ddsmt_fixpoints.sh CASE [CASE ...]
# Every call's result line is also appended to ddsmt_fixpoints.log in the repo root.
for c in "$@"; do
    for v in plain patched; do
        for i in 1 2 3 4 5; do
            line=$(DDSMT_VARIANT=$v scripts/ddsmt_best.sh $c hybrid 600)
            echo "$line" | tee -a ddsmt_fixpoints.log
            case "$line" in *finished*|*"test fails"*) break ;; esac
        done
    done
done
