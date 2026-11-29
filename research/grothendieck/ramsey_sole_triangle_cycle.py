"""Construct all labeled sole-triangle witnesses for a fixed omitted 012.
The structural proof supplies necessity; check sufficiency for each construction."""
from itertools import permutations, product, combinations
V=range(9); T=range(3); base=set(combinations(T,2)); count=0
for p in permutations(range(3,9)):
    G=[p[i:i+2] for i in (0,2,4)]
    if any(a>b for a,b in G):continue
    links=base|{(i,x) for i in T for x in G[i]}
    for flips in product(range(2),repeat=3):
        if sum(flips)%2!=1:continue
        E=links|{tuple(sorted((G[i][j],G[(i+1)%3][j^flips[i]]))) for i in T for j in range(2)}
        assert [t for t in combinations(V,3) if all(e in E for e in combinations(t,2))]==[(0,1,2)]
        assert all(any(e in E for e in combinations(t,2)) for t in combinations(V,4));count+=1
assert count==360;print(count,'labeled assignments for fixed omitted triangle')
