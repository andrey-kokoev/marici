"""Parent-only singleton contacts around the copied edge 10--19. Inspect
all four-sets exposed by flipping that edge; do not input 9 or finish rows.
Control: all legal alternative preparations on the same four free contacts.
Distinguish a prediction with an actual compatible pair from vacuity."""
from itertools import combinations as K
from check_parent_miss_capacity import solve_n
from check_finish_seat_necessity import parent
from check_marked_round_trip import prepare,append_rows

def singleton_frames(g):
    W=set(range(20));a,b=10,19
    if b not in g[a]:return []
    C=W-{a,b}-g[a]-g[b];out=[]
    for i,j in K(sorted(C),2):
        if j in g[i]:continue
        Q={a,b,i,j};private={u:sorted(v for v in W-Q if g[v]&Q=={u}) for u in Q};out.append((i,j,private))
    return out

g=parent((4,4));old=[r&set(range(19)) for r in g[:19]];_,r,free=prepare(old)
for i,j,t in singleton_frames(g):print('exposed',i,j,'singleton contacts',sorted(t.items()))
for k in range(len(free)+1):
    for f in K(sorted(free),k):
        try:h=append_rows(old,[(r-free)|set(f)])
        except AssertionError:continue
        frames=[(i,j,t) for i,j,t in singleton_frames(h) if all(len(x)==1 for x in t.values())];out=[]
        for i,j,t in frames:
            if 13 not in (i,j):continue
            v,=t[13];s,var,N=solve_n(h,3);x,A,B=N;ass=[-var[19,x],var[18,x],var[13,x]]+[var[u,w] for u in (18,19) for w in (A,B)]
            with s:out.append((v,[bits for bits in [(0,0),(0,1),(1,1)] if s.solve(assumptions=ass+[var[v,w]*(2*d-1) for w,d in zip((A,B),bits)])]))
        print('free',f,'qualifying frames',[(i,j) for i,j,t in frames],'predictions tested',out)
