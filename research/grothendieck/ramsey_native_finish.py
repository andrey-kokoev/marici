"""Predict exact finishes from a complete smaller, unrooted graph6 catalogue.
Usage: python ramsey_native_finish.py L d a < sources.g6
Each source has L-1-d vertices. The catalogue must contain every triangle-free
source with independence number <= a-1 exactly once. No finished graphs are
read or constructed. With --audit-prefix, check every d through L=10 using
r36_N.g6 files in the supplied cache and the saved exact-six counts as a check.
"""
import argparse
from collections import Counter, defaultdict
from csv import DictReader
from itertools import product
from math import factorial
from pathlib import Path
import sys


def independent_sets(adj):
    sets = [0]
    for v, neighbors in enumerate(adj):
        sets.extend(s | (1 << v) for s in sets[:] if not s & neighbors)
    return sets


def at_most(ind, b, d, cap):
    """Sum coefficients of the capped d-th power of the one-row polynomial."""
    if d > cap or b >= cap:
        return 0  # The arms or the root with a maximum outside set break the cap.
    tracked = [(x, len_x + d - cap) for x in ind
               if (len_x := x.bit_count()) + d > cap]
    if not tracked:
        return len(ind)**d
    limits = tuple(k for _, k in tracked)
    # Equal hit vectors give the same monomial, even for different rows.
    kernel = Counter(tuple(i for i, (x, _) in enumerate(tracked) if row & x)
                     for row in ind)
    states = {limits: 1}
    for step in range(1, d+1):
        left = d-step
        next_states = defaultdict(int)
        for deficit, ways in states.items():
            # A coordinate with deficit == left+1 must be hit by this row.
            required = {i for i, k in enumerate(deficit) if k > left}
            for hits, count in kernel.items():
                if not required.issubset(hits):
                    continue
                if left == 0:
                    next_states[()] += ways*count
                else:
                    rem = list(deficit)
                    for i in hits:
                        if rem[i]:
                            rem[i] -= 1
                    next_states[tuple(rem)] += ways*count
        states = next_states
    return states.get((), 0)


def two_outside_coefficients(d):
    """Lemma 4409: the full fixed-start polynomial on L=d+3 labels."""
    assert d >= 3
    return {d:4**d+3**d-4*2**d+2-d, d+1:4*2**d+d-3, d+2:1}


def exact(adj, d, a):
    ind = independent_sets(adj)
    b = max(x.bit_count() for x in ind)
    return at_most(ind, b, d, a) - at_most(ind, b, d, a-1)


def orbit_size(adj):
    # Use exact degree-preserving backtracking for automorphisms of the source.
    by_degree = defaultdict(list)
    for v, neighbors in enumerate(adj):
        by_degree[neighbors.bit_count()].append(v)
    candidates = [by_degree[row.bit_count()] for row in adj]
    order = sorted(range(len(adj)), key=lambda v: len(candidates[v]))
    image = [-1]*len(adj)

    def visit(i, used):
        if i == len(adj):
            return 1
        v = order[i]
        total = 0
        for u in candidates[v]:
            bit = 1 << u
            if used & bit or any((adj[v] >> w & 1) != (adj[u] >> image[w] & 1)
                                 for w in order[:i]):
                continue
            image[v] = u
            total += visit(i+1, used | bit)
        return total

    return factorial(len(adj))//visit(0, 0)


def graphs(lines, m):
    for line in lines:
        b = line.strip()
        if not b:
            continue
        assert b[0]-63 == m < 63 and len(b) == 1+(m*(m-1)//2+5)//6
        adj = [0]*m
        k = 0
        for j in range(m):
            for i in range(j):
                if (b[1+k//6]-63) & (32 >> (k%6)):
                    adj[j] |= 1 << i
                    adj[i] |= 1 << j
                k += 1
        yield adj


def predict(sources, d, a):
    n = 0
    for adj in sources:
        count = exact(adj, d, a)
        if count:
            n += orbit_size(adj)*count
    return n


def direct(adj, d, a):
    """Small test only: evaluate the residual maximum on every row tuple."""
    ind = independent_sets(adj)
    full = (1 << len(adj))-1
    alpha = [max(x.bit_count() for x in ind if x & mask == x) for mask in range(full+1)]
    total = 0
    for rows in product(ind, repeat=d):
        unions = [0]
        for row in rows:
            unions += [u | row for u in unions]
        total += max(1+alpha[full], max(j.bit_count()+alpha[full ^ u] for j,u in enumerate(unions))) == a
    return total


def audit(cache):
    # The census is only a comparison; no coefficient is read by predict().
    with Path(__file__).with_name('ramsey_signed_exact6.csv').open(newline='') as f:
        ref = {int(row['labels']): row for row in DictReader(f)}
    for adj in ([0]*3, [2, 1, 0], [2, 5, 2]):
        for d in range(5):
            for a in range(1, 7):
                assert exact(adj, d, a) == direct(adj, d, a)
    for L in range(6, 11):
        row = []
        for d in range(7):
            m = L-1-d
            if m > 0:
                with (cache/f'r36_{m}.g6').open('rb') as f:
                    value = predict(graphs(f, m), d, 6)
            else:
                value = int(m == 0 and max(1, d) == 6)
            assert value == int(ref[L][f'd{d}']), (L,d,value)
            row.append(value)
        print(L, *row)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cell', nargs='*', type=int, metavar='N')
    parser.add_argument('--audit-prefix', type=Path)
    args = parser.parse_args()
    if args.audit_prefix is not None:
        audit(args.audit_prefix)
    else:
        L, d, a = args.cell
        assert L >= 1 and d >= 0 and a >= 1
        m = L-1-d
        if m <= 0 or d > a:
            print(int(m == 0 and max(1, d) == a))
        else:
            print(predict(graphs(sys.stdin.buffer, m), d, a))
