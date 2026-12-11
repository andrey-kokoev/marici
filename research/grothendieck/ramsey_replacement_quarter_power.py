"""Classify connected quarter-density cores, by spanning trees. Standard Python.
Graph labels are arbitrary. The final spectra are sets: repeated labelled copies
of a core do not affect the result. See ramsey_replacement_quarter_power.md.
"""
from functools import lru_cache
from itertools import combinations


def tree_key(g):
    def rooted(v,p):
        return '('+''.join(sorted(rooted(w,v) for w in range(len(g)) if w!=p and g[v]>>w&1))+')'
    return min(rooted(v,-1) for v in range(len(g)))


def ranks(g):
    @lru_cache(None)
    def rank(s):
        if not s: return 1
        v=(s&-s).bit_length()-1; t=s^(1<<v)
        return rank(t)+rank(t&~g[v])
    return rank


def edges(g,u,v):
    a=list(g); a[u]|=1<<v; a[v]|=1<<u
    return tuple(a)


def eligible(g):
    f=ranks(g); ok=4*f((1<<len(g))-1)>=1<<len(g); f.cache_clear(); return ok


def high_trees():
    trees=[(0,)]
    while trees:
        yield trees
        nxt={}; n=len(trees[0])
        for g in trees:
            for v in range(n):
                if g[v].bit_count()==5: continue
                h=edges(g+(0,),v,n); key=tree_key(h)
                if key not in nxt and eligible(h): nxt[key]=h
        trees=list(nxt.values())


def supergraphs(g, pairs, start=0):
    full=(1<<len(g))-1; f=ranks(g); a=f(full); f.cache_clear()
    if 4*a<full+1:return
    if 4*a==full+1:
        yield g;return
    for i in range(start,len(pairs)):
        u,v=pairs[i]
        if g[u]&g[v] or max(g[u].bit_count(),g[v].bit_count())>=5:continue
        yield from supergraphs(edges(g,u,v),pairs,i+1)


def spectrum(g):
    n=len(g); sets=[0]
    for v in range(n): sets.extend([p|(1<<v) for p in sets if not p&g[v]])
    f=ranks(g); out={f(((1<<n)-1)^p) for p in sets};f.cache_clear();return out


def cores():
    from collections import defaultdict
    out=defaultdict(set)
    for trees in high_trees():
        n=len(trees[0]); print('order',n,'eligible trees',len(trees),flush=True)
        for t in trees:
            missing=[(u,v) for u,v in combinations(range(n),2) if not t[u]>>v&1 and not t[u]&t[v]]
            for g in supergraphs(t,missing):out[n].update(spectrum(g))
    return dict(out)


def rules():
    from collections import defaultdict
    c=cores(); path={3,4,5,6,8}; c[8].update(x*y for x in path for y in path)
    out=defaultdict(set)
    for n,bs in c.items():
        for b in bs:
            e=(b&-b).bit_length()-1; q=b>>e
            if q not in {1,3,5}:out[q].add((e,n-2-e))
    return {q:sorted((e,d) for e,d in opts if not any(u<=e and v<=d and (u,v)!=(e,d) for u,v in opts)) for q,opts in sorted(out.items())}


if __name__=='__main__':
    for q,opts in rules().items(): print('odd part',q,'(min j, min k-j)',opts)
