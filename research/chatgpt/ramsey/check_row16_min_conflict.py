"""Read the distinct masks printed by catalog_base14_rows.rs, one per line."""
import sys
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,run

p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=range(14);full=(1<<14)-1
T=sum(1<<i for i in V if m[i,16]);rows=set(map(int,sys.stdin));assert len(rows)==2866
# A catalogue row already avoids second fives. It gives a first four iff
# it takes all three vertices of a first triangle in the base.
tri=[sum(1<<i for i in q) for q in combinations(V,3) if all(m[e] for e in combinations(q,2))]
for name,L in [('catalogue',rows),('also [4,5]',{r for r in rows if all(r&t!=t for t in tri)})]:
    possible={full^(r^T) for r in L}
    for i in V:possible|={s&~(1<<i) for s in possible}
    missing=set(range(full+1))-possible;k=min(s.bit_count() for s in missing)
    print(name,len(L),'minimum conflicts:',[[(i,bool(T>>i&1)) for i in V if s>>i&1] for s in sorted(missing) if s.bit_count()==k], 'one-link alternatives:',[i for i in V if (T^(1<<i)) in L])
