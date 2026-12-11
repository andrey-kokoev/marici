"""Experimental order-18 write. Use only the current matrix, the sealed pivot
and the inherited batch labels. Host checks are separate. This policy does not
assume every [4,4] neighborhood should remain triangle-free.
"""
from collections import defaultdict
from itertools import combinations
from check_seed_copy_batch import build,append


def blue_pair_templates(g):
    """Already doubled pentagons in common second-class neighborhoods ([4,3]).
    Here it is the SECOND class that cannot contain a triangle. Copies of a
    position therefore meet each other in the first class.
    """
    V=set(range(len(g)));out={}
    for i,j in combinations(sorted(V),2):
        if j in g[i]:continue
        N=V-{i,j}-g[i]-g[j];bags=defaultdict(set)
        for v in N:bags[frozenset(N-{v}-g[v])].add(v)
        if sorted(map(len,bags.values()))!=[1,1,1,1,2]:continue
        # Second links between parts give a 2-regular simple quotient on five vertices.
        if all(sum(q>=s for s in bags.values())==2 and all(q>=s or not q&s for s in bags.values()) for q in bags):
            out[i,j]=(N,next(s for s in bags.values() if len(s)==2))
    return out


def next_nested(g,p,batch):
    V=set(range(len(g)));H=V-g[p]-{p}
    twins,=[(i,j) for i,j in combinations(sorted(H),2) if H&g[i]==H&g[j]]
    charts=blue_pair_templates(g);N,double=charts[twins];assert p in double
    u=min(double);ends=N-double-g[u]
    a,b=sorted(ends);assert b in g[a]
    # A copy at either end must take the whole first-class edge and must miss
    # every old common first neighbor. Keep the old first links except for
    # those mandatory omissions. This can work only at a triangle-free star
    # after the omissions (no edge left among the inherited neighbors).
    blocked=g[a]&g[b]
    v,=[v for v in ends if all(j not in g[i] for i,j in combinations(g[v]-blocked,2))]
    R={v}|(g[v]-blocked);B=set(twins)|blocked|(N-R)
    assert not R&B and ends<=R
    needs={frozenset(set(q)-B) for q in combinations(sorted(V-R),4) if all(j not in g[i] for i,j in combinations(q,2))}
    late=set()
    for opt in needs:
        h,=opt&batch;late.add(h)
    R|=late
    transfers=[]
    while True:
        before=len(R|B)
        B.update(i for i in V-R if any(y in g[x] for x,y in combinations(g[i]&R,2)))
        # If a new row distinguishes an existing pair of copies, do not put
        # that row INSIDE their already doubled pentagon. This is a policy,
        # not a forbidden-clique assertion. At least one anchor must be met.
        for edge,(_,pair) in charts.items():
            if not (pair&R and pair&B):continue
            if R.intersection(edge):continue
            rest=set(edge)-B;assert rest
            if len(rest)==1:
                h,=rest;R.add(h);transfers.append((edge,sorted(pair),h))
        assert not R&B
        if len(R|B)==before:break
    # Other unrequired links take the second class. Verify both legality and
    # preservation of each doubled position in any active chart.
    for edge,(_,pair) in charts.items():
        if R.isdisjoint(edge):assert pair<=R or R.isdisjoint(pair)
    assert all(any(j not in g[i] for i,j in combinations(q,2)) for q in combinations(R,3))
    assert all(any(j in g[i] for i,j in combinations(q,2)) for q in combinations(V-R,4))
    return R,(twins,N,double,ends,blocked,v,needs,late,transfers)


def grow():
    g,p,_,born,_=build();R,trace=next_nested(g,p,set(born.values()));append(g,R);return g,trace

if __name__=='__main__':
    g,trace=grow();print('nested copy trace',trace);print('first contacts',sorted(g[-1]))
