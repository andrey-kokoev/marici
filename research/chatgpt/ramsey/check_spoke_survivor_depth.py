"""Exact append-only depth test for the 63 cheap X on the spoke 28.
No budgets, contact restrictions, or predetermined signs after X."""
from check_spoke_five_release_records import run,enum,K
from check_minimum_release_batches import problem
from collections import Counter

def test(n,X,g):
    s,v=problem(g,n-28);good=set();cert=None
    with s:
        for x in X:
            if s.solve(assumptions=[v[i,28]*(1 if i in x else -1) for i in range(28)]):
                good.add(x)
                if cert is None:
                    m=set(s.get_model());h=[r.copy() for r in g];
                    for j in range(28,n):
                        r={i for i in range(j) if v[i,j] in m};h.append(r)
                        for i in r:h[i].add(j)
                    assert all(len({j in h[i] for i,j in K(q,2)})==2 for q in K(range(n),5));cert=h
    print(n,len(good),'of',len(X),flush=True);return good,cert
if __name__=='__main__':
    import sys
    g=run((3,5),False);F=set.intersection(*g[24:]);X=enum(g,F,6,[]);P=set(X)
    for n in range(31,int(sys.argv[1])+1):
        P,h=test(n,P,g)
        if not P:break
        print('minimum first masks',Counter(tuple(sorted(F-x)) for x in P),flush=True)
