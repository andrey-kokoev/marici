"""Fixed overwrite probe reads any of 21 pair values through the seven-site legality verdict."""
from itertools import combinations
V=range(7);P=list(combinations(V,2));T=[sum(1<<P.index(e) for e in combinations(t,2)) for t in combinations(V,3)]
def legal(m):return m!=0 and not any(m&t==t for t in T)
for k,(i,j) in enumerate(P):
 v=next(x for x in V if x not in (i,j));m=sum(1<<P.index(tuple(sorted((x,v)))) for x in (i,j));assert legal(m) and not legal(m|1<<k)
print('21 named coordinates: opposite final verdicts after identical overwrites on the other 20')
