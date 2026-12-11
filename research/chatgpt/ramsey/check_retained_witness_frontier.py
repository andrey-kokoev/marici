"""Conditional experiment: select anchor pairs from old witnesses, not from
output rows. Audit supplies slot count, NOT pole identities or fresh signs.
The same selector and partial-sign propagation are applied on all three inputs.
"""
from itertools import combinations, permutations
from check_local_square_double_return_36 import forward, root, one


def anchors(g,m,t):
    b,w,a=root(g,m,t); closing=(g[b]&g[a])-{w}
    # Read an oriented square as a partial relation. A missing opposite
    # gives the two ends of the original marked turn, not a virtual point.
    if not closing:return [frozenset((b,a))]
    s=(b,w,a,one(closing));result=[]
    for j,c in enumerate(s):
        # Look back from c, never forward along the same directed square.
        votes={frozenset((u,v)):len((g[u]&g[v]&g[s[(j+2)%4]])-set(s))
               for u,v in combinations(g[c]-{s[(j+1)%4]},2)}
        result.append(one(pair for pair in votes if votes[pair]==max(votes.values())))
    return result


def propagate(g,rows,k,count):
    O=tuple(g);X=list(range(max(O)+1,max(O)+1+count));V=O+tuple(X)
    def edge(a,b):return frozenset((a,b))
    def edges(q):return tuple(edge(i,j) for i,j in combinations(q,2))
    E=edges(V);D={edge(i,j):j in g[i] for i,j in combinations(O,2)}
    for x,r in zip(X,rows):
        for i in r:D[edge(x,i)]=True
    assert len(rows)<=count
    families=[(sign,[edges(q) for q in combinations(V,n)]) for sign,n in ((True,3),(False,k))]
    stars=[[e for e in E if v in e] for v in V]
    witnesses={e:[q for q in families[1][1] if e in q] for e in E if e&set(X)}
    while True:
        add={}
        def put(e,val):
            assert D.get(e,val)==val and add.get(e,val)==val
            if e not in D:add[e]=val
        for sign,qs in families:
            for q in qs:
                if any(D.get(e)==(not sign) for e in q):continue
                rem=[e for e in q if e not in D];assert rem
                if len(rem)==1:put(rem[0],not sign)
        for star in stars:
            pos=sum(D.get(e)==True for e in star);rem=[e for e in star if e not in D]
            hi=k-1;lo=len(V)-1-len(O);assert pos<=hi and pos+len(rem)>=lo
            if pos==hi or pos+len(rem)==lo:
                for e in rem:put(e,pos!=hi)
        for e,qs in witnesses.items():
            if not any(all(f==e or D.get(f)!=True for f in q) for q in qs):put(e,False)
        if not add:return X,D
        D.update(add)


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats={}
    for a in seed:
        for h in seed[a]:
            g=seed;t=None;m=(a,h)
            for k in (4,5,6):
                rows=anchors(g,m,t)  # old carrier only
                # If these obligations are adopted, two cannot use the same
                # fresh vertex: their combined ends contain an old first link.
                assert all(any(v in g[u] for u,v in combinations(r|s,2)) for r,s in combinations(rows,2))
                G,T=forward(g,m,t)  # validation fixture; also supplies conditional slot count
                new=G.keys()-g.keys(); matched=[one(v for v in new if r<=G[v]) for r in rows]
                assert len(set(matched))==len(rows)
                X,D=propagate(g,rows,k,len(new))
                # No order preference between unanchored slots. Verify soundness
                # under every permutation of those names (at most two here).
                for extra in permutations(new-set(matched)):
                    f={**{v:v for v in g},**dict(zip(X,matched+list(extra)))}
                    for e,val in D.items():
                        i,j=e;assert (f[i] in G[f[j]])==val
                gap=sum(len(e&set(X))==1 and e not in D for e in map(frozenset,combinations(set(g)|set(X),2)))
                freshgap=sum(frozenset(pair) not in D for pair in combinations(X,2))
                summary=len(rows),gap,freshgap
                assert stats.setdefault(k,summary)==summary
                g,t=G,T
    print('k: (distinct witnessed anchor rows, unknown seed contacts, unknown exterior pairs)',stats)

if __name__=='__main__':audit()
