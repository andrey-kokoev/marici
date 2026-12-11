"""Conditional extension lemma after reserving the three common slots A,B,C.
X denotes an arbitrary additional vertex. No endpoint is an input.
"""
from itertools import combinations
from check_slot_implications import state,derive


def partial():
    g=state();old=len(g);assert g[18]&g[19]=={3}
    assert derive(g,[('C',1,True)]) is None
    rows=derive(g,[('A',1,True)]);V=range(old+4);fixed={(i,j):j in g[i] for i,j in combinations(range(old),2)}
    for k,s in enumerate('ABC',old):
        R,B=rows[s]
        for value,W in [(True,R),(False,B)]:
            for i in W:fixed[i,k]=value
    for p in combinations(range(old,old+3),2):fixed[p]=False
    return V,fixed


def constraints(V,fixed):
    cs=[]
    for k,c in [(4,True),(5,False)]:
        for vs in combinations(V,k):
            q=[]
            for p in combinations(vs,2):
                if p not in fixed:q.append((p,not c))
                elif fixed[p]!=c:break
            else:cs.append((q,vs))
    return cs


def reduce_units(cs,known):
    v=known.copy();proof=[]
    while True:
        n=len(v)
        for q,vs in cs:
            if any(v.get(p)==c for p,c in q):continue
            left=[(p,c) for p,c in q if p not in v]
            if not left:return None,proof+[('conflict',vs)]
            if len(left)==1:
                p,c=left[0];v[p]=c;proof.append((p,c,vs))
        if len(v)==n:return v,proof


def implications(cs,edges,initial):
    # Compose sufficient conditions for individual links only.
    from check_slot_implications import signed_closure
    index={p:i for i,p in enumerate(edges)}
    lit=lambda p,c:2*index[p]+int(c)
    pre=signed_closure(2*len(edges),[tuple(lit(p,c) for p,c in q) for q,_ in cs],[lit(p,c) for p,c in initial.items()]);top=1<<(2*len(edges))
    if pre is None:return None
    return {p:c for p in edges for c in (False,True) if pre[lit(p,c)]&top}

if __name__=='__main__':
    V,fixed=partial();edges=[p for p in combinations(V,2) if p not in fixed];cs=constraints(V,fixed)
    from check_pivot_pair_exclusion import blocked_split
    g=state();x=23
    assert blocked_split(g,set(range(len(g)))-{18}-g[18]) is not None
    # X must meet 18. X cannot also meet 19: the common places are full.
    # Initially use only old vertices and the fixed row C. Then transfer to A,B.
    old_side=[(q,vs) for q,vs in cs if 20 not in vs and 21 not in vs]
    first=implications(old_side,edges,{(18,x):True,(19,x):False});assert len(first)==14
    rest,proof=reduce_units(cs,first);assert rest is not None and len(rest)==len(edges)==34
    assert not rest[6,20];print('X links from old graph and C:',sorted(first.items()))
    print('remaining unit writes:',proof)
    matrix={**fixed,**rest}
    assert len(matrix)==len(V)*(len(V)-1)//2
    assert not constraints(V,matrix)  # an empty residual clause would record a forbidden clique
    # Two further vertices would have the same contacts to every old vertex.
    # Neither class is available for their mutual link.
    for c,q in [(True,(6,8)),(False,(0,2,5))]:
        assert all(matrix[i,x]==c for i in q) and all(matrix[e]==c for e in combinations(q,2))
    print('legal order',len(V),'and no second X')
