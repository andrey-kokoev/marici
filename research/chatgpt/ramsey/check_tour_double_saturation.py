"""Exact one-site extension audit; free colors at every existing site."""
from itertools import combinations
from check_tip_bank_walk import red


def edge(i,j):
    i,j=sorted((i,j))
    if i>=34:return False
    if j>=34:return (i<17)==(j==34)
    if i//17==j//17:return red(i%17,j%17)
    return not red(i,j-17)


def search(clauses, n):
    # Clause IDs are packed into Python ints. Live[k] are the forbidden
    # k-colored sets not yet broken by an opposite assignment.
    incidence=[[0]*n for _ in range(2)];end=[[0]*n for _ in range(2)]
    live=[0,0]
    for t,(k,variables) in enumerate(clauses):
        flag=1<<t;live[k]|=flag
        for i in variables:incidence[k][i]|=flag
        end[k][max(variables)]|=flag
    def dfs(i,r,b):
        if i==n:
            yield ();return
        if not r & end[1][i]:
            for tail in dfs(i+1,r,b & ~incidence[0][i]):yield (1,)+tail
        if not b & end[0][i]:
            for tail in dfs(i+1,r & ~incidence[1][i],b):yield (0,)+tail
    return dfs(0,live[1],live[0])


if __name__=='__main__':
    order=[34,35]+[i+s for i in range(17) for s in (0,17)]
    tetra=[]
    for t in combinations(range(36),4):
        k=edge(*t[:2])
        if all(edge(i,j)==k for i,j in combinations(t,2)):
            tetra.append((int(k),tuple(sorted(order.index(i) for i in t))))
    sheets=[(k,tuple(i-2 for i in t)) for k,t in tetra if min(t)>=2]
    rows=list(search(sheets,34))
    assert set(rows)=={(0,1)*17,(1,0)*17}
    print('bare sheets: only the two opposite pole rows')
    assert next(search(tetra,36),None) is None
    print('double with both poles: saturated')
