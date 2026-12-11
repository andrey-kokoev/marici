"""Retain the two 13-vertex prefixes, then free short links in doubled ring coordinates.
The output target is 24, not a claim about all 42 positions."""
from itertools import combinations as K
from check_window_chain_45 import CHART,hit
from pysat.solvers import Solver

BASE=CHART+(4,7,13,24,30,33,36,41,42)
DIAG=CHART[:8]+(4,24,30,33,42)

def trial(coords,w,diag,budget):
    Q=set(CHART);P=set(DIAG) if diag else set();E=list(K(sorted(coords),2))
    ids={e:i+1 for i,e in enumerate(e for e in E if not (set(e)<=Q or set(e)<=P) and min((2*(e[1]-e[0]))%43,(2*(e[0]-e[1]))%43)<=w)}
    cs=[]
    for k,b in [(4,True),(5,False)]:
        for q in K(sorted(coords),k):
            c=[]
            for e in K(q,2):
                if e in ids:c.append(ids[e]*(-1 if b else 1))
                elif hit(*e)!=b:break
            else:cs.append(c)
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        s.conf_budget(budget);z=s.solve_limited()
        if z:
            m=set(s.get_model());flip={e for e,i in ids.items() if (i in m)!=hit(*e)}
            for k,b in [(4,True),(5,False)]:assert all(any((hit(*e)^(e in flip))!=b for e in K(q,2)) for q in K(sorted(coords),k))
            return z,sorted(flip)
        return z,[]

if __name__=='__main__':
    import sys
    if sys.argv[1:]==['--spoke24']:
        coords=CHART+(31,9,11,41,17,32,5,33,35,13,26)
        z,f=trial(coords,15,False,100000);assert z;print('24 verified; changes from Exoo:',len(f),f)
    else:
        w,mark,limit,a,b=map(int,sys.argv[1:]);z,f=trial(BASE+(a,b),w,mark,limit);print(z,f)
