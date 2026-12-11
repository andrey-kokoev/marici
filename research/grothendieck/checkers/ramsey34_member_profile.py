"""Group McKay's (3,4) parents by monochromatic totals and blue-triple member counts."""
from itertools import combinations
from urllib.request import urlopen
from collections import defaultdict


def profile(n, edges):
    blue = [t for t in combinations(range(n), 3) if not any(e in edges for e in combinations(t, 2))]
    sig = len(edges), len(blue), tuple(sorted(sum(v in t for t in blue) for v in range(n)))
    rows = [s for k in range(n+1) for s in combinations(range(n),k)
            if not any(e in edges for e in combinations(s,2)) and all(set(s).intersection(t) for t in blue)]
    return sig, rows


if __name__ == '__main__':
    for n in range(1,9):
        if n < 3:
            graphs = [set()] if n == 1 else [set(), {(0,1)}]
        else:
            graphs = []
            with urlopen(f'https://users.cecs.anu.edu.au/~bdm/data/r34_{n}.g6', timeout=10) as f:
                for b in f:
                    assert b[0]-63 == n
                    bits = ((x-63)>>k & 1 for x in b.strip()[1:] for k in range(5,-1,-1))
                    graphs.append({(i,j) for j in range(n) for i in range(j) if next(bits)})
        groups = defaultdict(list)
        for i,g in enumerate(graphs,1):
            sig, rows = profile(n,g)
            groups[sig].append((i,sorted(g),len(rows)))
        mixed = [v for v in groups.values() if len({bool(k) for _,_,k in v})>1]
        coarse = defaultdict(set)
        for sig,vs in groups.items(): coarse[sig[:2]].update(bool(k) for _,_,k in vs)
        print(n,len(graphs),len(groups),sum(len(v)>1 for v in groups.values()),len(mixed),sum(len(v)>1 for v in coarse.values()),'distinct counts collisions',sum(len({k for _,_,k in v})>1 for v in groups.values()))
        if mixed:print(mixed[0])
