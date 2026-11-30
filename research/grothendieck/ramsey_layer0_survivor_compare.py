"""Exact labeled survivor and extension histograms. uv run --with igraph python <file>.
A legal new plus-neighborhood is independent and meets every independent (k-1)-set.
Generate from empty until no graph remains. Check each orbit's accumulated weight
independently with its automorphism group. Histogram counts labeled parents."""
from collections import Counter,defaultdict
from math import factorial
from pathlib import Path
import json
import igraph as ig

def run(k):
 level={():1};n=0;out=[]
 while level:
    nxt=defaultdict(int);hist=defaultdict(Counter)
    for es,w in level.items():
        g=ig.Graph(n,es);assert w*g.count_automorphisms()==factorial(n)
        indep=[0]
        for i in range(n):
            nb=sum(1<<j for j in g.neighbors(i));indep.extend([x|(1<<i) for x in indep if not(x&nb)])
        rows=[x for x in indep if x.bit_count()==k-1];moves=[x for x in indep if all(x&s for s in rows)];hist['has_four' if any(x.bit_count()==4 for x in indep) else 'no_four'][len(moves)]+=w
        for x in moves:
            h=g.copy();h.add_vertices(1);h.add_edges([(i,n) for i in range(n) if x>>i&1]);h=h.permute_vertices(h.canonical_permutation());nxt[tuple(sorted(h.get_edgelist()))]+=w
    assert sum(d*c for H in hist.values() for d,c in H.items())==sum(nxt.values());out.append(dict(n=n,count=sum(level.values()),shapes=len(level),hist=hist));print(k,n,sum(level.values()),len(level),[(a,min(H),max(H),round(sum(d*c for d,c in H.items())/sum(H.values()),3),H[0]) for a,H in hist.items()],flush=True);level=nxt;n+=1
 out.append(dict(n=n,count=0,shapes=0,hist={}));return out
if __name__=='__main__':Path(__file__).with_suffix('.json').write_text(json.dumps({k:run(k) for k in [4,5]},indent=2)+'\n')
