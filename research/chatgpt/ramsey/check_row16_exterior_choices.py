"""Local row-16 obligations. Keep every non-exterior link as written."""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,run
from check_source_boundary_write import pivot,inherited_tip

p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5))
g=[{j for j in range(14) if i!=j and m[tuple(sorted((i,j)))]} for i in range(14)]
p=pivot(g);H=set(range(14))-g[p]-{p};tip=inherited_tip(g,set(range(8)))
V=set(range(16));R={v for v in V if m[v,16]};rules={}
for k,b in [(3,True),(4,False)]:
    # A monochrome old clique requires at least one opposite mark.
    fixed=(V-R if b else R)-H
    needs={frozenset(q)&H for q in combinations(range(16),k) if fixed.isdisjoint(q) and all(m[e]==b for e in combinations(q,2))}
    rules[not b]=[q for q in needs if not any(s<q for s in needs)]
    print('must contain a',not b,'mark:',sorted(map(sorted,rules[not b])))
legal=[set(q) for k in range(len(H)+1) for q in combinations(sorted(H),k) if all(set(q)&c for c in rules[True]) and all(c-set(q) for c in rules[False])];print('written:',sorted(R&H),'tip:',tip,'choices:',list(map(sorted,legal)))
assert R&H in legal and [q for q in legal if len(q)==max(map(len,legal))]==[H-{tip}]
