"""Exact coverage test on fixed nine sites for any list of equality groups.
Two proved one-omission shapes; no graph catalogue input."""
from itertools import combinations, permutations
V=range(9)
def shape(k):
    rim=range(3,9)
    if k==3:
        E=list(combinations(range(3),2))+[(i,3+(i-3+1)%6) for i in rim]+[(i,(i-3)%3) for i in rim]
    elif k==4:
        E=[(8,j) for j in range(4)]+[(4+i,j) for i in range(4) for j in (i,(i+1)%4)]+[(4,6),(5,7)]
    else:raise ValueError(k)
    E={tuple(sorted(e)) for e in E};bad=[t for r in (3,4) for t in combinations(V,r) if all((e in E)==(r==3) for e in combinations(t,2))];assert bad==[tuple(range(k))]
    return [[tuple(sorted((i,j))) in E for j in V] for i in V]
def uncovered(groups,k):
    E=shape(k);need=set(combinations(V,k))
    for p in permutations(V):
        if any(any(E[p[i]][p[j]]!=E[p[g[0][0]]][p[g[0][1]]] for i,j in g[1:]) for g in groups):continue
        need.discard(tuple(i for i in V if p[i]<k))
        if not need:break
    return sorted(need)
if __name__=='__main__':
    for name,gs in [('star',[[(0,1),(0,2),(0,3)]]),('striped nine-cycle',[[(i,(i+1)%9) for i in range(j,9,3)] for j in range(3)])]:
        for k in (3,4):
            miss=uncovered(gs,k);print(name,k,'missed',len(miss),miss[:3])
