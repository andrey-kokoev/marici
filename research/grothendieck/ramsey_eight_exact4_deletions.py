"""Eight-label Exactly 4: classify by legal single-edge additions and dense completions.
Run: uv run --with igraph python ramsey_eight_exact4_deletions.py"""
from collections import Counter
from itertools import combinations
from math import factorial
import igraph as ig

def key(g):return tuple(sorted(g.permute_vertices(g.canonical_permutation()).get_edgelist()))
level={()}
for n in range(8):
    nxt=set()
    for es in level:
        g=ig.Graph(n,es);adj=[sum(1<<j for j in g.neighbors(i)) for i in range(n)];ind=[0]
        for i,b in enumerate(adj):ind += [s|1<<i for s in ind if not s&b]
        for s in ind:
            h=g.copy();h.add_vertices(1);h.add_edges([(i,n) for i in range(n) if s>>i&1]);nxt.add(key(h))
    level=nxt
cell={e for e in level if ig.Graph(8,e).independence_number()==4}; peak=max(map(len,cell)); reaches={}; maximal=[]; totals=Counter(); by=Counter()
for es in sorted(cell,key=len,reverse=True):
    g=ig.Graph(8,es);w=factorial(8)//g.count_automorphisms();up=set()
    for edge in combinations(range(8),2):
        if edge in es:continue
        h=g.copy();h.add_edge(*edge);p=key(h)
        if p in cell:up.add(p)
    if not up:maximal.append((len(es),w,es))
    reaches[es]=len(es)==peak or any(reaches[p] for p in up);totals[reaches[es],0]+=1;totals[reaches[es],1]+=w;by[len(es),reaches[es]]+=w
assert sum(v for (r,i),v in totals.items() if i==1)==2710977
print('peak, reachable totals',peak,totals);print('maximal (edges, orbit weight):',[(m,w) for m,w,e in maximal]);print('counts by size',sorted(by.items()))
