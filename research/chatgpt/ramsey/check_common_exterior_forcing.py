"""One conditional write for all three steps. Input: old graph, target k,
and only the (currently separately obtained) new-to-old contact sets.
No pole, exterior shape, directed square, or new-to-new signs as input.
"""
from itertools import combinations
from check_local_square_double_return_36 import forward, backward, certify


def complete(old, contacts, k):
    O=set(old); X=set(contacts); assert not O & X
    G={i:set(ns) for i,ns in old.items()}
    for x,r in contacts.items():
        assert r<=O and all(v not in old[u] for u,v in combinations(r,2))
        G[x]=set(r)
        for v in r:G[v].add(x)
    independent=[set(q) for q in combinations(old,k-2)
                 if all(v not in old[u] for u,v in combinations(q,2))]
    pairs=list(combinations(X,2))
    for x,y in pairs:
        if any(q.isdisjoint(contacts[x]|contacts[y]) for q in independent):
            G[x].add(y);G[y].add(x)
    for x,y in pairs:
        # A forced common first neighbour forbids the other first links.
        # Do not interpret absence of a positive witness as a negative sign.
        if (y in G[x])==bool(G[x]&G[y]):raise ValueError('conflicting or unresolved pair')
    return G


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};counts={}
    for a in seed:
        for h in seed[a]:
            m=a,h;g=seed;t=None;seen={}
            def visit():
                state=m,t,frozenset((i,j,j in g[i]) for i in g for j in g if i!=j)
                assert seen.setdefault(len(g),state)==state
            visit()
            for _ in range(2):
                for k in (4,5,6):
                    fixture,t=forward(g,m,t); ext=fixture.keys()-g.keys()
                    rows={v:fixture[v]&g.keys() for v in ext}
                    G=complete(g,rows,k); assert G==fixture;certify(g,G,k)
                    pos=sum(j in G[i] for i,j in combinations(ext,2));tot=len(ext)*(len(ext)-1)//2
                    assert counts.setdefault(k,(pos,tot-pos))==(pos,tot-pos)
                    g=G;visit()
                for _ in range(3):g,t=backward(g,m,t);visit()
    print('Conditioned on seed contacts only; forced first/second exterior pairs:',counts,'; ten marks, twice.')

if __name__=='__main__':audit()
