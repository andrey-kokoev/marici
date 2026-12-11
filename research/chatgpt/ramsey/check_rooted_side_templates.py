"""Small rooted triangle-free graphs with no independent four, generated
from the fixed old vertices. Names of added vertices are canonical only
inside this audit. No graph catalogue and no endpoint data.
"""
from itertools import combinations,permutations,product
from functools import lru_cache


@lru_cache(None)
def names(tags):
    groups={}
    for j,t in enumerate(tags):groups.setdefault(t,[]).append(j)
    return tuple(tuple(j for g in pp for j in g) for pp in product(*(permutations(groups[t]) for t in sorted(groups))))


def templates(root):
    o=len(root);L=[{((),0):list(root)}]
    while L[-1]:
        nxt={}
        for graph in L[-1].values():
            n=len(graph);new=range(o,n+1)
            triples=[sum(1<<i for i in q) for q in combinations(range(n),3) if not any(graph[i]>>j&1 for i,j in combinations(q,2))]
            for r in range(1<<n):
                if r.bit_count()>3 or any(not r&t for t in triples):continue
                if any(r>>i&1 and (graph[i]&r or graph[i].bit_count()==3) for i in range(n)):continue
                h=[row|((r>>i&1)<<n) for i,row in enumerate(graph)]+[r]
                tags=tuple(h[i]&((1<<o)-1) for i in new);order=tuple(sorted(tags))
                # Quotient only permutations preserving the old labels.
                # Sort by old trace, then by the internal first-link bits.
                orders=names(tags);pairs=list(combinations(range(len(new)),2))
                edgecode=lambda perm:sum(((h[o+perm[i]]>>(o+perm[j]))&1)<<t for t,(i,j) in enumerate(pairs))
                code,pm=min((edgecode(pm),pm) for pm in orders);key=(order,code)
                if key not in nxt:
                    P=[*range(o),*(o+i for i in pm)]
                    nxt[key]=[sum(((h[i]>>a)&1)<<j for j,a in enumerate(P)) for i in P]
        L.append(nxt)
    return L[:-1]
