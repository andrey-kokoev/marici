"""Witnesses and an explicit rotation, discovered by propagating graph isomorphisms only."""
from r35_local_cyclic import *
surv=[];fmt=lambda t:''.join(map(str,sorted(t)))
for L in combinations_with_replacement(triples,4):
 if Counter(i for t in L for i in t)!=degrees:continue
 G=H.copy();G.add_edges_from((12,i) for i in range(8,12));G.add_edges_from((8+i,v) for i,t in enumerate(L) for v in t)
 fails=[t for t in combinations(G,5) if ind(G,t)];print([fmt(t) for t in L],fails[:1]);
 if not fails:surv.append((set(map(frozenset,L)),G))
A,B=surv
print('core symmetry',next(p for p in nx.isomorphism.GraphMatcher(H,H).isomorphisms_iter() if {frozenset(p[i] for i in t) for t in A[0]}==B[0]));G=A[1]
for p in nx.isomorphism.GraphMatcher(G,G).isomorphisms_iter():
 orb=[12];
 while p[orb[-1]] not in orb:orb.append(p[orb[-1]])
 if len(orb)==13:
    offsets=[k for k in range(1,13) if G.has_edge(12,orb[k])];assert all(G.has_edge(orb[i],orb[(i+k)%13])==(k in offsets) for i in range(13) for k in range(1,13));print('orbit',orb,'offsets',offsets);break
