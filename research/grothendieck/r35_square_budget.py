"""Local proof certificate: in a legal 13-site graph no edge lies in three squares.
See the derivation of the two residual types in the answer. Zero-indexed sites on the path.
"""
from itertools import combinations,product,permutations
V=range(5); pairs=list(combinations(V,2))
rep=(((0,2),(0,3),(1,4)),((1,4),(2,4),(0,3)))
def orbit(s):
 return {tuple(tuple(tuple(sorted(4-i if rev else i for i in side[j])) for j in p) for side in s[::d]) for rev,d,p in product((0,1),(1,-1),permutations(range(3)))}
for path,F in [(True,((0,1),(1,2),(2,3),(3,4))),(False,((0,1),(1,2),(2,3),(0,3)))]:
 opt=[t for t in product([x for x in pairs if x not in F],repeat=3) if set().union(*t)==set(V)]
 tables={(a,b) for a,b in product(opt,repeat=2) if all(sum(i in e for e in F+a+b)==4 for i in V) and all(set(x).isdisjoint(y) for x,y in zip(a,b))}
 assert tables==(orbit(rep) if path else set())
 for a,b in tables:
    assert any(S not in F and all(set(S).isdisjoint(x) or set(S).isdisjoint(y) for x,y in zip(a,b)) for S in pairs)
 print('path' if path else 'square+isolated',len(tables),'tables; all excluded')
