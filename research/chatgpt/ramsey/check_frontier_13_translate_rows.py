"""Test cyclic row transport from the frontier 13, omitting the two marked positions."""
from itertools import combinations
from collections import Counter
from check_frontier_local_writes import write_step
from pysat.solvers import Solver


def run():
    mark=(0,1);p={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for tag,k,n in [(None,4,8),(5,5,13)]:
        p,stats=write_step(p,mark,tag,k,n);assert not stats[-1]
    # Find a cyclic color symmetry that sends the tail of the mark to its head.
    def extend(a):
        if len(a)==13:
            c=[0];v=a[0]
            while v!=0:c.append(v);v=a[v]
            if len(c)==13:yield c
            return
        for v in p:
            if v not in a and all((j in p[len(a)])==(w in p[v]) for j,w in enumerate(a)):
                yield from extend(a+(v,))
    c=next(extend((1,)));V=range(13);F=(1<<13)-1
    def rot(x,d):return ((x<<d)|(x>>(13-d)))&F
    def mask(q):return sum(1<<i for i in q)
    def cliques(k,b):return [mask(q) for q in combinations(V,k) if all((c[j] in p[c[i]])==b for i,j in combinations(q,2))]
    def table(k,b):
        qs=cliques(k,b);return [any(x&q==q for q in qs) for x in range(F+1)]
    y2,n3,n4=table(2,True),table(3,False),table(4,False)
    extras=tuple(range(15,26));counts=Counter()
    for x in range(F+1):
        if n4[F^x]:continue
        counts['one row']+=1
        # Every cyclic separation up to sign occurs among the eleven copies.
        if any(y2[x&rot(x,d)] and n3[F^(x|rot(x,d))] for d in range(1,7)):continue
        counts['pair test']+=1
        rows={i:rot(x,i-13) for i in extras};ids={pair:i+1 for i,pair in enumerate(combinations(extras,2))}
        with Solver(name='g4') as s:
            for k,b in [(4,True),(5,False)]:
                for h in range(2,k+1):
                    old=cliques(k-h,b)
                    for q in combinations(extras,h):
                        common=F
                        for i in q:common &= rows[i] if b else F^rows[i]
                        if any(t&common==t for t in old):s.add_clause([(-1 if b else 1)*ids[z] for z in combinations(q,2)])
            if s.solve():
                m=set(s.get_model());edge=lambda i,j:(c[j] in p[c[i]]) if j<13 else bool(rows[j]>>i&1) if i<13 else ids[i,j] in m
                for k,b in [(4,True),(5,False)]:assert not any(all(edge(i,j)==b for i,j in combinations(q,2)) for q in combinations((*V,*extras),k))
                print('SAT',x,counts,'new Y edges',[z for z,i in ids.items() if i in m]);return
    print('exhausted',F+1,'cycle',c,dict(counts))

if __name__=='__main__':run()
