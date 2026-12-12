"""Certificate: record 91 of https://users.cecs.anu.edu.au/~bdm/data/r45_24.g6 ."""
from itertools import combinations

g6 = r'W?CXCMYsTQLQp?QhiZKjNbx?uAh]uEdsMgZk[RfBXXiMeHU'
bits = ''.join(f'{ord(c)-63:06b}' for c in g6[1:])
Y = {(i,j) for (i,j), b in zip(((i,j) for j in range(24) for i in range(j)), bits) if b=='1'}
assert len(bits) == 276 and ord(g6[0])-63 == 24

def edge(i,j): return tuple(sorted((i,j))) in Y

def extend(mapping, available):
    i = len(mapping)
    if i==17: return mapping
    for v in available:
        if all(edge(v,w)==((i-j)%17 in squares) for j,w in enumerate(mapping)):
            m=extend(mapping+[v],available-{v})
            if m: return m

squares = {i*i%17 for i in range(1,17)}
m = extend([], {i for i in range(24) if 6288881>>i&1})
assert m and all(edge(m[i],m[j]) == ((i-j)%17 in squares) for i,j in combinations(range(17),2))
for n, forbidden in [(4, True), (5, False)]:
    assert not any(all(edge(i,j)==forbidden for i,j in combinations(s,2)) for s in combinations(range(24),n))
print('old labels 0..16 map to', m, '; new vertices', sorted(set(range(24))-set(m)))
