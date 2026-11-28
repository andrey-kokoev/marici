"""Compare all abstract graph symmetries to signed axis permutations on the period lattice."""
from r35_straight_walk import adj,cycles
from itertools import product,permutations
import networkx as nx
walk=cycles[0];G=nx.Graph((i,j) for i,L in enumerate(adj) for j in L);iso={tuple(p[i] for i in walk) for p in nx.isomorphism.GraphMatcher(G,G).isomorphisms_iter()};aff=set();stabilizer=[]
for swap,ex,ey in product(range(2),(-1,1),(-1,1)):
    u,v=(5*ex,ey) if swap else (ex,5*ey)
    if (v-5*u)%13:continue
    det=(-1)**swap*ex*ey;stabilizer.append((u%13,det));
    for b in range(13):aff.add(tuple(walk[(u*x+b)%13] for x in range(13)))
assert aff==iso
print('linear lifts (multiplier, determinant)',sorted(stabilizer),'all abstract symmetries',len(iso))
