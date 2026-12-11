"""37 -> 38. Meet just the marked edge on the seed and minimize first
contacts. Separate unrestricted extension audit: enumerate every order of
new vertices, including repeated footprints, and both possible mutual signs.
No coordinates, target rows, or prescribed stopping order in the search."""
from collections import Counter
from itertools import combinations
from math import factorial
from pathlib import Path
from random import Random
import json
from check_spoke_last_seed_triple import build_to_36, local as triple_write
from check_spoke_seed_edge_boundary_write import legal, add55, verify


def build_to_37():
    g, S, A = build_to_36()
    r, _, _ = triple_write(g, S, A, set(range(5)), 0)
    return add55(g, r), S, A


def local(g, seed, edge):
    a,b = edge
    assert b in g[a] and {a,b} <= seed
    rows = list(legal(g, {a,b}, seed-{a,b}))
    best = min(map(len, rows))
    row, = [r for r in rows if len(r) == best]
    return row, rows


def triangle(g, vertices, first):
    return any(all((j in g[i]) == first for i,j in combinations(q,2))
               for q in combinations(vertices,3))


def after(g, rows, r):
    # Each s is already legal individually on g. Any new bad five must
    # contain BOTH appended vertices and three old vertices of the same sign.
    # Do not exclude s == r: distinct vertices may have the same old links.
    V = set(range(len(g)))
    for s in rows:
        if not triangle(g, r & s, True):
            yield s | {len(g)}
        if not triangle(g, V-(r|s), False):
            yield s


def profile(g, rows):
    counts = Counter({len(g):1})
    for r in rows:
        counts.update(profile(add55(g,r), list(after(g,rows,r))))
    return counts


def audit():
    g, _, _ = build_to_37()
    seed = set(range(5))
    row, pair = local(g,seed,(0,1))
    assert len(pair) == 2 and row|{14} in pair and 14 not in row
    perm = list(range(len(g)))
    Random(3738).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i,ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved,pi(seed),(perm[0],perm[1]))[0] == pi(row)

    all_rows = list(legal(g,set(),set()))
    counts = Counter({len(g):1}); branch = {}
    for r in all_rows:
        h = add55(g,r)
        candidates = list(after(g,all_rows,r))
        if r in pair:
            assert set(map(frozenset,candidates)) == set(map(frozenset,legal(h,set(),set())))
        p = profile(h,candidates)
        counts.update(p); branch[frozenset(r)] = max(p)
    assert max(counts) == branch[frozenset(row)] == 42 and branch[frozenset(row|{14})] == 41

    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text()); out = add55(g,row)
    assert [sorted(i for i in ns if i < j) for j,ns in enumerate(out)] == d['first_contacts_per_row'][:38]
    verify(receipt)
    # Five distinct projections give 5! distinct ordered versions of the
    # recorded completion. They exhaust the unrestricted terminal count.
    projections = {frozenset(i for i in ns if i<len(g)) for ns in d['first_contacts_per_row'][len(g):]}
    assert len(projections) == 5 and counts[42] == factorial(5)
    assert projections == {r for r,top in branch.items() if top == 42}
    print('row', sorted(row), 'ordered prefixes', sorted(counts.items()),
          'branch maxima (miss/meet 14)', branch[frozenset(row)], branch[frozenset(row|{14})])


if __name__ == '__main__':
    audit()
