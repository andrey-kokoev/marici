"""A bounded, search-free signed-state transducer. Three local incidence
cases; no target index, size table, target rows, SAT, trial fills or trial
cuts. Counts and clique witnesses below the transducer are audit only.
"""
from itertools import combinations


def one(xs):
    x, = xs
    return x


def root(g,m,t):
    # Project the marked pentagon relation onto its final turn. The frame
    # need not be unique, but all surviving turns must agree.
    a,h=m; keep=set(g) if t is None else set(g)-{t}-g[t]
    turns={(b,w,a) for n in (g[h]-{a})&keep for b in (g[n]-{h})&keep
           for w in (g[b]&g[a]&keep)-{h,n} if len({a,h,n,b,w})==5}
    return one(turns)


def forward(g,m,t):
    b,w,a=root(g,m,t); other=(g[b]&g[a])-{w}
    G={v:set(ns) for v,ns in g.items()}
    def fresh():
        v=max(G)+1; G[v]=set();return v  # allocation only
    def link(i,j):G[i].add(j);G[j].add(i)
    if not other:
        p,x,y=fresh(),fresh(),fresh()
        for i,j in ((b,x),(a,x),(w,y),(p,x),(p,y)):link(i,j)
        return G,p
    s=(b,w,a,one(other)); S=set(s); out=[g[v]-S for v in s]
    widths={len(row) for row in out}
    if widths=={1}:
        p=fresh(); arm=[fresh() for _ in s]
        for j,c in enumerate(s):
            for u in (p,c,one(out[(j+1)%4]),one(out[(j+2)%4])):link(arm[j],u)
    elif widths=={2}:
        # Copy the square and its exits. For each opposite pair, any old
        # independent four missed by BOTH copies would extend to a forbidden
        # six. Take the earlier copy in directed-square order to repair it.
        arm=[fresh() for _ in s]
        for j,c in enumerate(s):
            link(arm[j],arm[(j+1)%4])
            for u in out[j]:link(arm[j],u)
        for j in (0,1):
            missed=set(g)-out[j]-out[j+2]
            demands=[set(q) for q in combinations(missed,4)
                     if not any(v in g[u] for u,v in combinations(q,2))]
            common=set.intersection(*demands)
            link(arm[j],one(u for u in common if not g[u]&out[j]))
    else:raise ValueError('unsupported square boundary')
    return G,t


def backward(g,m,t):
    d=min(map(len,g.values())); low={v for v in g if len(g[v])==d}
    if t in low and len(low)!=len(g):
        cut={t}|g[t];t=None
    elif len(low)==len(g):
        b,w,a=root(g,m,t);S={b,w,a,one((g[b]&g[a])-{w})}
        p=one(v for v in g.keys()-S if not g[v]&S);cut={p}|g[p]
    else:
        # Of the low-degree edges, one misses the marked tail and all its
        # neighbours. Read its square which avoids the retained centre.
        a,_=m; far=low-{a}-g[a];u,v=one((i,j) for i,j in combinations(far,2) if j in g[i])
        x,y=one((x,y) for x in g[u]-{v,t} for y in (g[x]&g[v])-{u,t})
        cut={u,v,x,y}
    return {v:g[v]-cut for v in g.keys()-cut},t


def certify(g,G,k):
    old=set(g); assert all(G[i]&old==g[i] for i in old)
    edges={frozenset((u,v)) for u in G for v in G[u]}
    assert all(u not in G[u] and all(u in G[v] for v in G[u]) for u in G)
    assert all(not G[u]&G[v] for u,v in edges)
    necessary=set()
    for q in combinations(G,k):
        es=edges.intersection(map(frozenset,combinations(q,2)));assert es
        if len(es)==1:necessary.update(es)
    assert all(e in necessary for e in edges if e-old)


def audit():
    for labels in (list(range(5)),[21,-3,45,7,2]):
        seed={v:{labels[(j-1)%5],labels[(j+1)%5]} for j,v in enumerate(labels)}
        for a in seed:
            for h in seed[a]:
                g=seed;m=(a,h);t=None;seen={}
                def visit():
                    obs=m,t,frozenset((i,j,j in g[i]) for i in g for j in g if i!=j)
                    assert seen.setdefault(len(g),obs)==obs
                visit()
                for _ in range(2):
                    for k in (4,5,6):
                        G,t=forward(g,m,t);certify(g,G,k);g=G;visit()
                    # Relabel the terminal carrier as a separate inverse control.
                    perm={v:-3*v+1 for v in g}; R={perm[v]:{perm[w] for w in g[v]} for v in g}; tag=perm[t]
                    for n in (13,8,5):
                        R,tag=backward(R,(perm[a],perm[h]),tag)
                        _,saved,rows=seen[n];assert tag==(None if saved is None else perm[saved])
                        assert {(i,j,j in R[i]) for i in R for j in R if i!=j}=={(perm[i],perm[j],s) for i,j,s in rows}
                    for _ in range(3):g,t=backward(g,m,t);visit()
                    assert g==seed and t is None and set(seen)=={5,8,13,17}
    print('Two labelings x ten marks x two full 5-8-13-17-13-8-5 returns. Ordered signs, mark, centre, terminal necessity and relabeled cuts passed.')

if __name__=='__main__':audit()
