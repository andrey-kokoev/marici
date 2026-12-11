#!/usr/bin/env bash
# Run in WSL. Usage: bash ramsey_replacement_root_ab.sh NEW_RESULT_DIRECTORY
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
cache=${RAMSEY_CACHE:-$HOME/.cache/ramsey-nauty}
d=$(realpath -m "${1:?new result directory required}"); mkdir "$d"; cd "$d"
unset REMOVED HIGH_ONLY
export LC_ALL=C
# Split at depth 9 before cutoff-dependent pruning starts at depth 10.
# Fixed residue selected before timing. Disable adaptive split changes.
args=(-ctd3X-7x999999999 20 "${RESIDUE:-123}/2048")
printf '%s\n' "${args[*]}" > args
sha256sum "$src"/ramsey_replacement_{prune.c,extend_band.py} "$cache"/{zgeng.o,run18/b4} > inputs.sha256
TIMEFORMAT='wall=%3R'
{ time python3 "$src/ramsey_replacement_extend_band.py" "$cache/run18/b4" cert; } >cert.log 2>&1
inc="$cache/tools/usr/include"
gcc -O3 -march=native -DCUTOFF_EXPERIMENT -DSEARCH_PROGRESS -DWORDSIZE=32 -DMAXN=32 -DORDER=20 -I"$inc" -I"$inc/nauty" -I"$inc/x86_64-linux-gnu" -I"$inc/x86_64-linux-gnu/nauty" "$src/ramsey_replacement_prune.c" "$cache/zgeng.o" "$cache/tools/usr/lib/x86_64-linux-gnu/libnautyW1.a" -lm -o scan
export CERT=$d/cert
worker(){ local c=$1; { time TEST_CUTOFF=$c ./scan "${args[@]}" >"$c.part"; } 2>"$c.log" || return 1
 grep -q '^>Z ' "$c.log" && grep -q '^total callbacks=' "$c.log" && mv "$c.part" "$c.pairs"; }
worker 6049 & a=$!; worker 8000 & b=$!; rc=0; wait "$a" || rc=1; wait "$b" || rc=1; ((rc==0))
cmp 6049.pairs 8000.pairs
{ grep -HE '^total callbacks=|^>Z |^wall=' {6049,8000}.log; sha256sum *.pairs; } > complete.tmp
mv complete.tmp complete
