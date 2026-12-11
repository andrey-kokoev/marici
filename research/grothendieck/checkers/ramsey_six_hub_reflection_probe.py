"""One-outside-contact sector of the twelve distinct masks on six hubs."""
from itertools import combinations, permutations
from collections import defaultdict

V=tuple(range(6)); E=set(combinations(V,2))
def act(p,e):return tuple(sorted(p[i] for i in e))
def image(p,S):return frozenset(act(p,e) for e in S)
G=list(permutations(V))
# Collect labelled versions by type, without counting relabelings as new parents.
types={}
for M in combinations(sorted(E),3):
    if M in types:continue
    for p in G:types[tuple(sorted(image(p,M)))]=M

for axis in (0,1):
    s=tuple((axis-i)%6 for i in V); stats=defaultdict(set); example={}
    for rep in sorted(set(types.values())):
        H=[p for p in G if image(p,rep)==set(rep)]
        orbits={image_tuple for e in E-set(rep) for image_tuple in [frozenset(act(p,e) for p in H)]}
        for M,t in types.items():
            if t!=rep or image(s,M)!=set(M):continue
            f=sum(act(s,e)==e for e in E-set(M));stats[(rep,len(orbits))].add(f)
            example.setdefault((len(orbits),f),M)
    print('reflection',s)
    for k,v in sorted(stats.items()):print(k,sorted(v))
    print('examples',example)
