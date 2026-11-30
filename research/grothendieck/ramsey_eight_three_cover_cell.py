"""Eight labels, Exactly 5: counts and deletion arrows by minimum-cover roles.
uv run --with igraph python ramsey_eight_three_cover_cell.py"""
from collections import Counter
from math import factorial
from pathlib import Path
import csv
import igraph as ig

level={()};hist=Counter()
for n in range(9):
    nxt=set()
    for es in level:
        g=ig.Graph(n,es);ind=[0]
        for i in range(n):
            nb=sum(1<<j for j in g.neighbors(i));ind += [x|(1<<i) for x in ind if not x&nb]
        if any(x.bit_count()>5 for x in ind):continue
        if n<8:
            for x in ind:
                h=g.copy();h.add_vertices(1);h.add_edges([(i,n) for i in range(n) if x>>i&1]);nxt.add(tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist())))
            continue
        covers=[255^x for x in ind if x.bit_count()==5]
        if covers:
            core=255;union=0
            for c in covers:core&=c;union|=c
            hist[core.bit_count(),(union^core).bit_count()]+=factorial(n)//g.count_automorphisms()
    level=nxt
rows=[]
for (c,s),w in sorted(hist.items(),reverse=True):
    t=8-c-s; assert w*t%8==0 and w%28==0;diag=w*t//8;rows.append((c,s,t,w,diag,w-diag,w//28))
assert tuple(map(sum,zip(*[r[3:] for r in rows])))==(1840468,1027012,813456,65731)
with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['forced','flexible','outside','count','diagonal','vertical','units']);wr.writerows(rows)
print(rows)
