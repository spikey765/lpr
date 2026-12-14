#!/bin/bash
# Run ddSMT on a case and keep its smallest result.
# Usage (repo root, venv active):  scripts/ddsmt_best.sh CASE [hybrid|ddmin|hierarchical] [SECONDS]
# Run it repeatedly: each call starts from the current result file.
# "finished" means ddSMT stopped by itself (a fixed point); "capped" means it hit the time limit;
# "ddSMT error" means ddSMT itself failed, and the last line of its error output is shown.
#
# Two variants, chosen with DDSMT_VARIANT:
#   plain   (default)  the installed ddSMT 2.0.6; result in cases/CASE/ddsmt_best.smt2, first start = input.smt2
#   patched            tools/ddsmt_patched (ddSMT 2.0.6 + lpr.patch); result in cases/CASE/ddsmt_patched_best.smt2,
#                      first start = ddsmt_best.smt2, i.e. it tries to go past plain ddSMT's fixed point.
#                      LPR_PATCHES (default strings,sorts,bv) chooses which patches are switched on.

C=cases/$1
S=${2:-hybrid}      # ddSMT strategy
CAP=${3:-150}       # time limit in seconds

if [ "${DDSMT_VARIANT:-plain}" = patched ]; then
    OUT=$C/ddsmt_patched_best.smt2
    [ -f $OUT ] || cp $C/ddsmt_best.smt2 $OUT
    DDSMT="env PYTHONPATH=$PWD/tools/ddsmt_patched python3 -m ddsmt"
else
    OUT=$C/ddsmt_best.smt2
    [ -f $OUT ] || cp $C/input.smt2 $OUT
    DDSMT=ddsmt
fi

# Refuse to start if the start file does not show the bug: ddSMT would otherwise shrink it to nothing.
$C/test.sh $PWD/$OUT || { echo "$1: test fails on start file"; exit 1; }

t=$(date +%s)
before=$(wc -c < $OUT)
err=$(timeout $CAP $DDSMT -j2 --strings --strategy $S --ignore-output $OUT $C/tmp.smt2 $PWD/$C/test.sh 2>&1 >/dev/null)
rc=$?
case $rc in 0) end=finished ;; 124) end=capped ;; *) end="ddSMT error: $(echo "$err" | tail -1)" ;; esac

# Keep ddSMT's output only if it is smaller.
[ -f $C/tmp.smt2 ] && [ $(wc -c < $C/tmp.smt2) -lt $(wc -c < $OUT) ] && mv $C/tmp.smt2 $OUT
rm -f $C/tmp.smt2

$C/test.sh $PWD/$OUT && ok=bug-present || ok=BUG-LOST
echo "$ok $1 ${DDSMT_VARIANT:-plain} $S rc=$rc $before -> $(wc -c < $OUT) B in $(( $(date +%s)-t ))s $end"
