"""Experimental common internal writer. Inputs are only the old graph, the
first-class OLD contacts of each new vertex, and the two forbidden sizes.
There is no argument for a star, matching, copy role, or internal link.
"""
from itertools import combinations
from dataclasses import dataclass


@dataclass
class WireTrace:
    forced: dict       # internal link -> (class, witnessing clique)
    copies: dict       # internal link -> (class, old role witnesses)
    defaults: set      # unsupported internal links written second-class


def wire_footprints(g,contacts,target):
    n=len(g); old=set(range(n)); V=range(n+len(contacts)); new=V[n:]
    rows=[set(r) for r in contacts]
    if any(not r<=old for r in rows): raise ValueError('an old-contact row contains a new or unknown label')
    f={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    f.update({(i,j):i in rows[j-n] for i in old for j in new})
    clauses=[]
    for k,c in zip(target,(True,False)):
        for q in combinations(V,k):
            edges=list(combinations(q,2))
            if all(f.get(e,c)==c for e in edges):
                clauses.append(([e for e in edges if e not in f],not c,q))
    trace=WireTrace({},{},set())
    while True:
        before=len(f)
        for edges,c,q in clauses:
            if any(f.get(e)==c for e in edges):continue
            unknown=[e for e in edges if e not in f]
            if not unknown:raise ValueError(f'forbidden clique: {q}')
            if len(unknown)==1:
                e,=unknown;f[e]=c;trace.forced[e]=(c,q)
        if before==len(f):break
    for x,y in combinations(new,2):
        e=x,y
        if e in f:continue
        X,Y=rows[x-n],rows[y-n];witnesses={}
        for p in X&Y:
            N=g[p]
            left={v for v in N if g[v]&N==X&N}
            right={w for w in N if g[w]&N==Y&N}
            for v in left:
                for w in right-{v}:witnesses[p,v,w]=w in g[v]
        colors=set(witnesses.values())
        if len(colors)>1:raise ValueError('old copies disagree')
        if colors:
            c,=colors;f[e]=c;trace.copies[e]=(c,set(witnesses))
        else:
            f[e]=False;trace.defaults.add(e)
    # Check the one matrix produced, without probing a different assignment.
    if any(not any(f[e]==c for e in edges) for edges,c,_ in clauses):
        raise ValueError('internal write fails a clique obligation')
    return [{j for j in V if i!=j and f[tuple(sorted((i,j)))]} for i in V],trace
