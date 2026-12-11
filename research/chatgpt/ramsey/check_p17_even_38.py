"""Direct certificate: keep all 17 old coordinates, add five even-turn orbits.
No SAT dependency. Orbit IDs follow first pair in lexicographic order.
"""
from itertools import combinations
from check_diagonal_double_twice import bad_cliques


def graph():
    sq={x*x%17 for x in range(1,17)};t=[9*i%17 for i in range(17)]
    for k in (8,8,2,2,1):
        n=len(t);t.extend(n+(j+1)%k for j in range(k))
    first={2,4,5,6,10,11,12,15,17,18,20,22,23,25,28,29,31,34,35,36,37,41,44,47,48,49,52,55,56,59,60,63,67,68,69,71,73,74,75,77,78}
    f={};a=0
    for i,j in combinations(range(38),2):
        if j<17:f[i,j]=(j-i)%17 in sq;continue
        if (i,j) in f:continue
        a+=1
        while (i,j) not in f:
            f[i,j]=a in first;i,j=sorted((t[i],t[j]))
    assert all(f[tuple(sorted((t[i],t[j])))]==b for (i,j),b in f.items())
    g=[{j for j in range(38) if i!=j and f[tuple(sorted((i,j)))]} for i in range(38)]
    assert next(bad_cliques(g,5),None) is None
    return g

if __name__=='__main__':
    g=graph();print('Verified order',len(g))
