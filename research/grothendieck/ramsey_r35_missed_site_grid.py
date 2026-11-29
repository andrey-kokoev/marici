"""Finite grid lemma in the catalogue-free missed-site argument. Three nonempty
disjoint rectangles in the binary square have two contained in a common line."""
from itertools import combinations,product
G=set(product(range(2),repeat=2));lines=[{z for z in G if z[i]==b} for i,b in product(range(2),repeat=2)]
R=[{p} for p in G]+lines+[G];types={}
for a,b,c in combinations(R,3):
 if a&b or b&c or c&a:continue
 s=tuple(sorted(map(len,(a,b,c))));types[s]=types.get(s,0)+1
 assert any(sum(t<=line for t in (a,b,c))>=2 for line in lines)
print(types)
