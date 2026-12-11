"""A marked-axis decoder and a necessary symmetry test (python-sat)."""
from itertools import combinations
from pysat.solvers import Solver

seed=((-1,0),(1,0),(1,1),(0,2),(-1,2))
sites={(0,0)}; orbit=seed
for _ in range(4):
    sites.update(orbit); orbit=[(-y,x) for x,y in orbit]

def red(p,q,vs):
    n=0
    for z in vs:
        if z in (p,q):continue
        d=sum((a-c)*(b-c) for a,b,c in zip(p,q,z))
        n+=d<0 or (d==0 and abs(z[0])==1)
    return n%2==0


def possible(symmetry):
    key=lambda p,q:tuple(sorted((p,q)))
    edges={p:i+1 for i,p in enumerate(combinations(sorted(sites),2))}
    clauses=[]
    for four in combinations(sorted(sites),4):
        row=[edges[p] for p in combinations(four,2)]
        clauses.extend([row,[-i for i in row]])
    for i,j in combinations(range(5),2):
        h=edges[key(seed[i],seed[j])]; clauses.append([h if j-i in (1,4) else -h])
    if symmetry:
        mirror=lambda p:(p[0],-p[1])
        for (p,q),i in edges.items():
            j=edges.get(key(mirror(p),mirror(q)))
            if j and i!=j:clauses.extend(([-i,j],[i,-j]))
    with Solver(name='cadical195',bootstrap_with=clauses) as solver:return solver.solve()

if __name__=='__main__':
    assert all(red(seed[i],seed[j],seed)==(j-i in (1,4)) for i,j in combinations(range(5),2))
    assert not red(seed[0],seed[1],sites)
    print('marked axis decoder loses marked edge')
    assert not possible(True)
    print('with reflection equalities: UNSAT')
    assert possible(False)
    print('without reflection equalities: SAT')
