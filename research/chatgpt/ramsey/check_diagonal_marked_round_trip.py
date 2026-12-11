"""Direct diagonal chain. The second leg uses lexicographic legal-row search;
its UNSAT stop proves one-vertex maximality, not maximum order.
"""
from itertools import combinations
from pysat.solvers import Solver


def obligations(g,k):
    return [[(-1 if b else 1)*(i+1) for i in q]
            for q in combinations(range(len(g)),k-1) for b in (False,True)
            if all(g[i][j]==b for i,j in combinations(q,2))]


def grow(g,k):
    while True:
        cs=obligations(g,k)
        with Solver(name='cadical195',bootstrap_with=cs) as s:
            if not s.solve(): return
            pins=[]
            for j in range(1,len(g)+1):
                pins.append(-j if s.solve(assumptions=pins+[-j]) else j)
        row=[v>0 for v in pins];assert all(any(row[abs(v)-1]==(v>0) for v in cl) for cl in cs)
        for i,r in enumerate(g):r.append(row[i])
        g.append(row+[False])


def freeze(g):return tuple(tuple(r) for r in g)

def restrict(g,n):return [r[:n] for r in g[:n]]

if __name__=='__main__':
    xs=[0,1,3,7,8];xs+=sorted(set(range(17))-set(xs));sq={i*i%17 for i in range(1,17)}
    g=[[(x-y)%17 in sq for y in xs] for x in xs];p=freeze(restrict(g,5));r=freeze(g)
    assert all(any(p[i][j]!=b for i,j in combinations(q,2)) for q in combinations(range(5),3) for b in (False,True))
    assert all(any(r[i][j]!=b for i,j in combinations(q,2)) for q in combinations(range(17),4) for b in (False,True))
    grow(g,5);print('Paley route',5,17,len(g),17,5,flush=True)
    assert all(len({g[i][j] for i,j in combinations(q,2)})==2 for q in combinations(range(len(g)),5))
    assert freeze(restrict(g,17))==r and freeze(restrict(restrict(g,17),5))==p
    h=[list(row) for row in p];grow(h,4);n=len(h);h4=freeze(h);grow(h,5)
    assert freeze(restrict(h,n))==h4 and freeze(restrict(restrict(h,n),5))==p
    assert all(len({h[i][j] for i,j in combinations(q,2)})==2 for q in combinations(range(len(h)),5))
    print('same lex writer at both steps',5,n,len(h),n,5)
