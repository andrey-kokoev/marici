#!/usr/bin/env bash
# Replay the pentagon obstruction and the three exterior-only marked counts.
set -euo pipefail
cd "$(dirname "$0")"
if [[ -z ${GENG:-} ]]; then
  GENG=$(command -v nauty-geng || command -v geng || true)
  if [[ -z $GENG ]]; then
    t="$HOME/.cache/ramsey-nauty/tools/usr"; GENG="$t/bin/nauty-geng"
    export LD_LIBRARY_PATH="$t/lib/x86_64-linux-gnu:$t/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
  fi
fi
d=$(mktemp -d); trap 'rm -rf -- "$d"' EXIT
python3 ramsey_pentagon_transfer.py
"${CXX:-g++}" -O3 -std=c++17 ramsey_bound_five_pentagon.cpp -o "$d/count"
for m in 10 11 12; do
  low=0; if ((m==12)); then low=1; fi
  "$GENG" -q "-td${low}D5" "$m" | "$d/count" > "$d/ramsey-bound5-$((m+5)).out"
done
python3 ramsey_bound_five_count.py "$d"
