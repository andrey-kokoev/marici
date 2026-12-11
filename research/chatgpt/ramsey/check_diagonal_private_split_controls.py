"""Factor the two differing preparations into independent toggles on 6,14.
Check legality, existence of X, and the first loss of a common seat. For a
lost pair, release one assumption at a time, without assuming finish rows."""
from itertools import combinations as K, product
from check_parent_miss_capacity import solve_n
from check_finish_seat_necessity import parent
from check_marked_round_trip import prepare,append_rows
from check_diagonal_third_common import rows
base=parent((4,4));src=[z&set(range(19)) for z in base[:19]];_,record,free=prepare(src)
# Ignore every old-clique obligation involving either toggle edge. This
# weaker one-row test gives a common proof before choosing either bit.
from pysat.solvers import Solver
cs=[]
for size,on in ((3,True),(4,False)):
    for q in K(range(20),size):
        if 19 in q and (6 in q or 14 in q):continue
        if all((j in base[i])==on for i,j in K(q,2)):cs.append([(-1 if on else 1)*(v+1) for v in q])
with Solver(name='cadical195',bootstrap_with=cs) as s:
    a=[14,19,-20];assert s.solve(assumptions=a)
    assert all(not s.solve(assumptions=a+[v+1]) for v in (2,14,16))
assert all(j not in base[i] for i,j in K((2,14,16,19),2) if (i,j)!=(14,19))
for b6,b14 in product((False,True),repeat=2):
    r=(record-free)|{10}|({6} if b6 else set())|({14} if b14 else set());bad=[q for q in K(sorted(r),3) if all(j in src[i] for i,j in K(q,2))]+[q for q in K(sorted(set(range(19))-r),4) if all(j not in src[i] for i,j in K(q,2))];print('row19 first on 6,14',b6,b14,'forbidden old sets',bad)
    if bad:continue
    h=append_rows(src,[r]);xs=rows(h,[13,18],[19]);print('X count',len(xs),'always first',sorted(set.intersection(*xs)) if xs else [])
    for k in (1,2):
        s,var,new=solve_n(h,k+1);x,*seats=new;seats=tuple(seats);basic=[var[18,x],-var[19,x]]+[var[v,w] for v in (18,19) for w in seats]
        with s:
            for x13 in (False,True):
                a=basic+[var[13,x]*(1 if x13 else -1)];print('  seats',k,'X--13',x13,'possible # meeting 9',[t for t in range(k+1) if s.solve(assumptions=a+[var[9,w]*(1 if i<t else -1) for i,w in enumerate(seats)])])
