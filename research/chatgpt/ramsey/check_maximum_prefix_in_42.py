"""Necessary condition only, not a forward construction. Can a known
42-vertex [5,5] control retain ANY maximum [4,5] phase (24 vertices)?
Test both choices of first color. SAT variables select the retained subset;
a clause forbids retaining a first four. The host already excludes fives.
"""
from itertools import combinations
from sys import argv
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from search_r55_catalogue_extension import DATA,read6

def scan(g,b,k=24):
    n=len(g);cs=[]
    for i in range(n):
        near=[j for j in range(i+1,n) if (j in g[i])==b]
        for q in combinations(near,3):
            if all((h in g[j])==b for j,h in combinations(q,2)):cs.append([-v-1 for v in (i,*q)])
    cs+=CardEnc.atleast(list(range(1,n+1)),k,encoding=EncType.totalizer).clauses
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        if not s.solve():return None
        return sorted(v-1 for v in s.get_model() if 1<=v<=n)[:k]
if __name__=='__main__':
    start,stop=(map(int,argv[1:3]) if len(argv)>2 else (0,1));lines=DATA.read_text().splitlines();assert 0<=start<stop<=len(lines)
    for i in range(start,stop):
        g=read6(lines[i]);w=[scan(g,b) for b in (True,False)]
        if any(s is not None for s in w):print('candidate',i,w,flush=True);break
    else:print('No maximum [4,5] subset; catalogue indices',start,'to',stop-1,'both colors.',flush=True)
