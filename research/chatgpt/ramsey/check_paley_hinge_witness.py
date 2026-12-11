"""Test a joint construction by restricting the quadratic-residue relation.
Normalize the pivot sites to 0 and 1; permit sign reversal of the host.
The two restrictions differ only at the pivot. Requires python-sat.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_hinge_pivots import family

HOST=range(17)
RES={i*i%17 for i in range(1,17)}

def sign(a,b):return 1 if (a-b)%17 in RES else 2


def place(row,n,pivot,need_flip=True):
    edges=list(combinations(range(n),2)); a,b=edges[pivot]
    def var(i,x):return 1+17*i+x
    for rev in (False,True):
        def color(x,y):return 3-sign(x,y) if rev else sign(x,y)
        with Solver(name='g4') as s:
            for i in range(n):
                s.add_clause([var(i,x) for x in HOST])
                for x,y in combinations(HOST,2):s.add_clause([-var(i,x),-var(i,y)])
            s.add_clause([var(a,0)]);s.add_clause([var(b,1)])
            for (i,j),v in zip(edges,row):
                for x in HOST:
                    for y in HOST:
                        if x==y or v not in (0,color(x,y)):s.add_clause([-var(i,x),-var(j,y)])
            common=[x for x in range(2,17) if sign(0,x)==sign(1,x)==2]
            for x,y in (combinations(common,2) if need_flip else ()): 
                if sign(x,y)==2:
                    for i in range(n):
                        for j in range(n):s.add_clause([-var(i,x),-var(j,y)])
            if s.solve():
                m=set(s.get_model());return [next(x for x in HOST if var(i,x) in m) for i in range(n)],rev
    return None


def audit():
    for size in (1,2,3):
        for hs in combinations(range(4),size):
            h,a=next((h,a) for h,a in ((0,4),(3,1),(1,4),(2,1)) if h in hs)
            cache={};fail=[]
            for i,(r,n,idx) in enumerate(family(hs)):
                p=idx[a,a,h];key=r,n,p
                if key not in cache:cache[key]=place(*key)
                if cache[key] is None:fail.append(i)
            print(hs,'fails',fail,flush=True)

if __name__=='__main__':audit()
