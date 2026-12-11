"""Inverse of the TWO tested forward routes on their images. Input: only
an endpoint adjacency list. Enumerate all forward preimages up to relabeling;
never use a birth log from the input. This is a recognition method, not a
local deletion rule. Count ambiguity in batches separately from graph maps."""
from itertools import combinations
from random import Random
from check_marked_round_trip import (two_arm_step,initial_pair,shared_square,spoke_layer,complementing_turn,entry_row,append_rows,source_step,marks,prepare,write_batch)

def model(via):
    p,_=two_arm_step(initial_pair());g,C,U=shared_square(p,(0,1));sizes=[len(p),len(g)]
    g=spoke_layer(g,C,U) if via==(3,5) else complementing_turn(g,C,U)[0];sizes.append(len(g));g=append_rows(g,[entry_row(g,set(range(5)),set(range(8)),via)[0]]);sizes.append(len(g));g=source_step(g,earlier=set(range(8)));sizes.append(len(g))
    while list(marks(g)):
        _,r,_=prepare(g);g=append_rows(g,[r]);sizes.append(len(g))
    _,m,_=write_batch(g);n=max(j for i,j in m)+1;sizes.append(n);return [{j for j in range(n) if j!=i and m[tuple(sorted((i,j)))]} for i in range(n)],sizes

def bijections(g,h):
    if len(g)!=len(h):return
    def sig(a,i):return len(a[i]),tuple(sorted(len(a[j]) for j in a[i]))
    def walk(d,image):
        if not d:yield image;return
        i=min(d,key=lambda i:len(d[i]))
        for j in sorted(d[i]):
            rest={u:{w for w in opts-{j} if (u in g[i])==(w in h[j])} for u,opts in d.items() if u!=i}
            if all(rest.values()):yield from walk(rest,{**image,i:j})
    yield from walk({i:{j for j in range(len(h)) if sig(g,i)==sig(h,j)} for i in range(len(g))},{})

def invert(h):
    for via in [(3,5),(4,4)]:
        g,sizes=model(via)
        for f in bijections(g,h):
            path=tuple(frozenset(f[i] for i in range(n)) for n in sizes);edge=f[0],f[1]
            yield via,path,edge,f

if __name__=='__main__':
    from check_square_source_growth import run
    for via in [(3,5),(4,4)]:
        g,sizes=model(via);pi=list(range(24));Random(173).shuffle(pi);h=[set() for _ in pi]
        for i,r in enumerate(g):h[pi[i]]={pi[j] for j in r}
        inv=list(invert(h));paths={p for _,p,_,_ in inv};print(via,'recognized',set(v for v,*_ in inv),'maps',len(inv),'histories',len(paths),'possibilities per stage',[(n,len({p[k] for p in paths})) for k,n in enumerate(sizes)],'oriented seeds',len({(p[0],e) for _,p,e,_ in inv}),flush=True)
        assert len(inv)==1 and inv[0][0]==via
        # Erase the endpoint context: a source alone need not identify its eight.
        n=sizes[2];source=[r&set(range(n)) for r in g[:n]];eights={frozenset(f[i] for i in range(8)) for f in bijections(source,source)};print('standalone source',n,'possible previous eights',len(eights));assert len(eights)==(13 if via==(3,5) else 34)
        for v,p,e,f in inv:
            seed=[{j for j in range(5) if f[j] in h[f[i]]} for i in range(5)];_,m,_=run(seed,(0,1),v)
            assert all(m[i,j]==(f[j] in h[f[i]]) for i,j in combinations(range(24),2))
