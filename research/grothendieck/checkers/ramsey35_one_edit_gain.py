"""Exhaust one-edge gross gains on the 8-vertex graph6 Ramsey(3,5) catalogue."""
from collections import Counter
from itertools import combinations
import sys


def run(path):
    n = 8
    allsets = range(1 << n)
    tally = Counter()
    best = None
    parents = 0
    with open(path, 'rb') as stream:
        for record, line in enumerate(stream, 1):
            b = line.strip()
            assert b[0] - 63 == n
            bits = ((c-63) >> k & 1 for c in b[1:] for k in range(5,-1,-1))
            pairs = [(i,j) for j in range(n) for i in range(j)]
            edges = {(i,j) for i,j in pairs if next(bits)}
            def independent_sets(edges):
                masks = [1<<i | 1<<j for i,j in edges]
                return [s for s in allsets if all(s&m != m for m in masks)]
            def rows(ind, blocks):
                return {s for s in ind if all(s&b for b in blocks)}
            independent = independent_sets(edges)
            assert max(map(int.bit_count, independent)) <= 4
            blocks = [b for b in independent if b.bit_count() == 4]
            before = rows(independent, blocks)
            assert not any(all(tuple(sorted(p)) in edges for p in combinations(t,2)) for t in combinations(range(n),3))
            parents += 1
            for i,j in pairs:
                if (i,j) in edges or any(tuple(sorted((i,k))) in edges and tuple(sorted((j,k))) in edges for k in range(n)):
                    continue
                after_ind = independent_sets(edges | {(i,j)})
                after_blocks = [b for b in after_ind if b.bit_count() == 4]
                if not after_blocks: continue
                after = rows(after_ind, after_blocks)
                gain = len(after-before)
                tally[gain] += 1
                if best is None or gain > best[0]:
                    best = gain,record,(i,j),sorted(edges),len(blocks),len(after_blocks),len(before-after),len(before),len(after)
    print('parents',parents,'eligible edits',tally.total(),'histogram',sorted(tally.items()),'above 15',sum(v for k,v in tally.items() if k>15))
    print('best (gross, record, edit, old edges, old/new blockers, loss, old/new legal rows)',best)

if __name__=='__main__':run(sys.argv[1])
