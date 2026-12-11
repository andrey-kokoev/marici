"""Audit live/terminal collisions for the (3,5) horizontal and member profile."""
from collections import defaultdict
from urllib.request import urlopen


def inspect(n, edges):
    adj = [0]*n
    for i,j in edges:
        adj[i] |= 1<<j
        adj[j] |= 1<<i
    ss = [0]
    for i,neighbors in enumerate(adj):
        ss += [s | 1<<i for s in ss if not s & neighbors]
    fours = [s for s in ss if s.bit_count()==4]
    sig = (len(edges), sum(s.bit_count()==3 for s in ss), len(fours),
           tuple(sorted(sum(t>>i & 1 for t in fours) for i in range(n))))
    return sig, sum(all(s&t for t in fours) for s in ss)


def catalogue(n):
    if n<=2:
        yield []
        if n==2: yield [(0,1)]
        return
    with urlopen(f'https://users.cecs.anu.edu.au/~bdm/data/r35_{n}.g6', timeout=15) as f:
        for b in f:
            assert b[0]-63 == n
            bits=((x-63)>>k & 1 for x in b.strip()[1:] for k in range(5,-1,-1))
            yield [(i,j) for j in range(n) for i in range(j) if next(bits)]


if __name__ == '__main__':
    first=True
    for n in range(1,14):
        groups=defaultdict(list)
        for num,edges in enumerate(catalogue(n),1):
            sig, count=inspect(n,edges)
            groups[sig].append((num, count, edges))
        mixed=[(k,v) for k,v in groups.items() if len({bool(x[1]) for x in v})>1]
        print(n, num, len(groups), sum(len(v)>1 for v in groups.values()), len(mixed),flush=True)
        if mixed and first:
            k,v=mixed[0];print('witness',k,next(x for x in v if x[1]),next(x for x in v if not x[1]),flush=True);first=False
