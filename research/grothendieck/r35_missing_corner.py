"""All embeddings of an induced marked wedge with extra sites in the forced graph. Root transitively fixed."""
from r35_straight_walk import adj
from itertools import combinations,permutations
from collections import defaultdict
v=12
for m in range(3,8):
 types=defaultdict(dict)
 for a,b in combinations(adj[v],2):
    other=(adj[a]&adj[b])-{v};assert len(other)<=1
    for extra in combinations(sorted(set(range(12))-{a,b}-other),m-3):
        # Exact labeled type, canonical up to endpoint exchange and permutations of extras.
        key=min(tuple(int(y in adj[x]) for x,y in combinations((v,i,j,*p),2)) for i,j in ((a,b),(b,a)) for p in permutations(extra));types[key][bool(other)]=(a,b,extra,other)
 forced=[(k,h[True]) for k,h in types.items() if set(h)=={True}];print('size,types,forced-new',m,len(types),len(forced))
 if forced:
    for k,h in forced[:6]:print('edges in canonical roles', [e for e,present in zip(combinations(range(m),2),k) if present], 'sample',h)
    break
