"""Fixed labels: three apex copies, then a first clique missing all three."""
from itertools import combinations as K
from ramsey_forward_constructor import initial_pair, two_arm_step
from check_square_source_growth import run

ROWS=[(2,3,5,6,7,10,11,13,15,16,19,20,23),
      (1,3,4,5,9,12,15,16,17,18,19,20,21,22,23),
      (0,4,5,6,7,8,12,13,14,15,17,18,22,23)]

def clauses(hosts,n):
    V=range(24);cs=set();var=lambda i,j:1+i+24*j
    for g in hosts:
        for q in K(V,4):
            if not any(g[e] for e in K(q,2)):
                for j in range(n):cs.add(tuple(var(i,j) for i in q))
        for k in range(2,n+1):
            for q in K(V,5-k):
                if all(g[e] for e in K(q,2)):
                    for js in K(range(n),k):cs.add(tuple(-var(i,j) for i in q for j in js))
    cs=list(cs);a=24*n
    # Name the interchangeable rows in lexicographic order.
    for j in range(n-1):
        prev=[]
        for i in V:
            u,v=var(i,j),var(i,j+1);cs.append(prev+[-u,v]);a+=1
            cs.extend([prev+[u,v,a],prev+[-u,-v,a]]);prev=[-a]
    return cs

if __name__=='__main__':
    import sys
    p,_=two_arm_step(initial_pair());hosts=[run(p,(0,1),v)[1] for v in ((3,5),(4,4))]
    for old in hosts:
        g=old.copy()
        for j in range(24,30):
            for i in range(j):g[i,j]=i<24 if j<27 else i>=27 or i in ROWS[j-27]
        assert all(len({g[e] for e in K(q,2)})==2 for q in K(range(30),5))
    print('Same three rows verified on both hosts.')
    if '--four' in sys.argv:
        from pysat.solvers import Solver
        with Solver(name='cadical195',bootstrap_with=clauses(hosts,4)) as s:assert not s.solve()
        print('No common four rows with this wiring.')
