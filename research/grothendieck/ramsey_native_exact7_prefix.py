"""Replay the Exactly 7 degree prefix from smaller sources only.

Compile ramsey_r37_orbit_prefix.rs with rustc -O, then pipe
    ramsey_r37_orbit_prefix 9 7 --source-prefix | python ramsey_native_exact7_prefix.py
The generator supplies one triangle-free source of each shape with alpha <= 6
and order at most 9. The finish counts come from the one-arm polynomial.
"""
from collections import defaultdict
from csv import DictReader
from math import comb
from pathlib import Path
import sys

from ramsey_forbidden_pattern_recursion import exact as pattern_count
from ramsey_native_finish import graphs, predict, two_outside_coefficients


def main():
    sources = defaultdict(list)
    for line in sys.stdin.buffer:
        line = line.strip()
        if line:
            m = line[0]-63
            sources[m].extend(graphs([line], m))
    assert set(sources) == set(range(10))
    with Path(__file__).with_name('ramsey_signed_exact6.csv').open(newline='') as f:
        six = {int(r['labels']):r for r in DictReader(f)}
    print('labels,alpha,' + ','.join(f'd{d}' for d in range(8)))
    for L in range(7,11):
        counts = [predict(sources[L-1-d], d, 7) if d<L else 0 for d in range(8)]
        # Removing the isolated root leaves the previous row's Exactly 6.
        assert counts[0] == sum(comb(L-2,d)*int(six[L-1][f'd{d}']) for d in range(7))
        if L <= 8:
            assert counts == [pattern_count(L,d,7) for d in range(8)]
        # Two outside vertices: all finishes have maximum d, d+1, or d+2.
        d=L-3
        assert counts[d] == two_outside_coefficients(d).get(7,0)
        print(f'{L},7,' + ','.join(map(str,counts)), flush=True)


if __name__ == '__main__':
    main()
