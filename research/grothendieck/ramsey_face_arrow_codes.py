"""Three face summaries. A reframe changes only focus and order of presentation;
keys remain named pairs. Count assignments to ab,ac,bc, not marks on endpoints.
No independent-six constraint can live on this single face."""
from itertools import product, permutations
edges=('ab','ac','bc');F=[s for s in product('+-',repeat=3) if s!=('+',)*3]
def completions(t):return frozenset(s for s in F if all(v=='?' or v==w for v,w in zip(t,s)))
def fired(t):return tuple(e for e,v in zip(edges,t) if v!='+') if t.count('+')==2 else ()
def encode(t):return frozenset(e for e,v in zip(edges,t) if v=='+')
views=[edges,edges[1:]+edges[:1],edges[2:]+edges[:2]]
assert len({s[:2] for s in F})==4 and len({fired(s) for s in F})==4
for s in F:
 pos=encode(s);assert len(pos)<=2
 view=lambda order:tuple((e,'+' if e in pos else '-') for e in order)
 d=dict(view(views[1]));assert tuple((e,d[e]) for e in views[2])==view(views[2]);assert tuple(d[e] for e in edges)==s
partial={completions(t) for t in product('+-?',repeat=3)}-{frozenset()}
assert len(partial)==23
print('legal full states:',len(F),'projection:',4,'current named inferences:',4,'distinct positive sets:',len({encode(t) for t in F}),'feasible partial-state meanings:',len(partial))
