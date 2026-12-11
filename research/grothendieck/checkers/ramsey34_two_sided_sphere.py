"""Test one face per distinct reversible triple, with a separate opposite-side table.
The two face colors are side labels, not Ramsey edge colors.
"""
from itertools import combinations, permutations
from ramsey34_signed_latin_branches import solve

for n,plus,branch in ((5,{0,2},4),(6,{0,2},5)):
    t=solve(n,plus,branch)
    A=[f for f in combinations(range(n),3) if t[f[0]][f[1]]==f[2]]
    print(n,'side A faces',A,'required',n-2)
    if n==6:
        # Local screen on seed edge 0,2: a second apex distinct from the
        # first must also have its two other edges in the side-A skeleton.
        edges={tuple(sorted(e)) for f in A for e in combinations(f,2)}
        print('other possible apices at 0,2:',[z for z in range(n) if z not in (0,2,t[0][2]) and (0,z) in edges and tuple(sorted((2,z))) in edges])
        # Any face-bicolored sphere on six vertices has degree four at all
        # vertices; its three absent edges form a matching.
        unavailable=[(i,t[i][i]) for i in range(n) if t[i][i]!=i]
        print('forced missing edges from seed:',unavailable[:3])
assert 8*7//2-8>3*8-6
