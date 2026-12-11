"""Trial tagged handoff, not part of the current constructor. Start with the
closed finish-column pair and positive entry contacts. Among common misses,
take only contacts seen by a cover tag that the given endpoint meets, on a
still-unhit second triangle. Use the same rule on both routes. Verify all fives."""
from itertools import combinations as K
from check_finish_seat_necessity import parent
from check_pivot_reservation_write import select,write_chart

def handoff(m,c,verbose=False):
    n=1+max(j for i,j in m);V=set(range(n));g=[{v for v in V if u!=v and m[tuple(sorted((u,v)))]} for u in range(n)];A=set(range(8));S=set(range(5));T=A-S
    def mono(s,b):return all(m[e]==b for e in K(sorted(s),2))
    needs=[set(s) for s in K(sorted(V),4) if mono(s,False)];F=set()
    for W in (S,T):
        here=[s for s in needs if W&s];units=set().union(*(W&s for s in here if len(W&s)==1));assert all(units&s for s in here);F.update(units);needs=[s for s in needs if not W&s]
    F.update(v for v in V-A if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v]));R=[F|{v}|g[v] for v in (c.p,c.q)];free=V-set.union(*R);tri=[set(s) for s in K(sorted(free),3) if mono(s,False)];active=set().union(*tri);minimum=[]
    for k in range(len(active)+1):
        minimum=[s for s in K(sorted(active),k) if all(set(s)&t for t in tri)]
        if minimum:break
    extra=[]
    for u in (c.p,c.q):extra.append(active&set().union(*(g[t] for t,_ in c.covers if t in g[u])))
    if verbose:print('tags',c.covers,'old triangles',len(tri),'minimum repairs',minimum,'assigned contacts',list(map(sorted,extra)))
    H=[s.copy() for s in g]
    for x,r in enumerate([s|e for s,e in zip(R,extra)],n):
        H.append(r);[H[v].add(x) for v in r]
    for q in K(range(n+2),5):assert len({j in H[i] for i,j in K(q,2)})==2,q
    return H,len(tri),extra

def trial(via):
    g=parent(via);c=select(g);_,m,_=write_chart(g,c);H,_,_=handoff(m,c,True);print(via,'checked order',len(H),'new mutual second')
if __name__=='__main__':
    for via in ((3,5),(4,4)):trial(via)
