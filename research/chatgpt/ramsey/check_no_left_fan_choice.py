"""Obstruction to a first-fan rule based only on observations seen so far.
Enumerate extensions with both pivot signs available. No external solver.
"""
from itertools import combinations,product
from check_free_cut_extensions import refute
from check_slant_hinges_free_cut import geom,observations,specialization,QQ,X,Poly


def profile(k):
    xs,t=observations(k,(0,1,2));p,g=geom(k);P,Q,R,S,N=p
    gp=xs.index(g(0,P));assert gp==5 and xs[:5]==list(p)
    edges=list(combinations(range(len(xs)),2));ids={e:i for i,e in enumerate(edges,1)}
    def edge(x,y):return tuple(sorted((xs.index(x),xs.index(y))))
    pivot=edge(N,g(0,N));unknown=[edge(z,g(0,P)) for z in (S,N)]
    assert all(not t[e] for e in [pivot,*unknown])
    clauses=[]
    for f in combinations(range(len(xs)),4):
        es=[e for e in combinations(f,2) if e!=pivot]
        for c in (1,2):
            if not any(t[e]==c for e in es):clauses.append(tuple((1 if c==1 else -1)*ids[e] for e in es if not t[e]))
    allowed=[v for v in product((1,-1),repeat=2) if not refute(clauses+[(a*ids[e],) for a,e in zip(v,unknown)])]
    def unit(a,b):return sum((s[0]-z[0])**2 for s,z in zip(a,b))==4*k**0
    tests=unit(g(1,P),g(2,Q)),unit(g(1,P),g(0,S))
    return tuple(t[e] for e in combinations(range(6),2)),allowed,tests

if __name__=='__main__':
    a=profile(QQ(4,3));b=profile(specialization(Poly(X**2-16*X+9,X,domain=QQ)))
    assert a[0]==b[0] and a[1]==[(1,-1),(-1,-1)] and b[1]==[(1,1)]
    assert a[2]==(True,False) and b[2]==(False,True)
    print('Identical first six-site observations. Extendible first fans:',a[1],b[1])
