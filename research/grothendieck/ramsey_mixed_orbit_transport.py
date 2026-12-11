"""Quotient live rectangle states by old-parent automorphisms only.
Keep the map taking the raw successor to its representative on each named edge.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations
from ramsey_mixed_live_grade import parents,compile_state,trim,direct


def run(g,order):
    q=(2,1,0,0);I,raw=compile_state(g,q);N=len(I);A=(1<<N)-1;n=len(g)
    perms=[p for p in permutations(range(n)) if all((g[i]>>j&1)==(g[p[i]]>>p[j]&1) for i,j in combinations(range(n),2))]
    def move(v,p):return sum(1<<p[i] for i in range(len(p)) if v>>i&1)
    act=[tuple(I.index(move(s,p)) for s in I) for p in perms];inv=[tuple(p.index(i) for i in range(N)) for p in act]
    @lru_cache(None)
    def mask(v,k):return move(v,act[k])
    def image(st,k):
        d,bs=st;return tuple(mask(x,k) for x in d),tuple(sorted(tuple(mask(x,k) for x in b) for b in bs))
    @lru_cache(None)
    def rep(st):return min((image(st,k),k) for k in range(len(act)))
    start=trim((A,)*4,[tuple(b if j>>i&1 else A for i in order) for j,b in raw],True)
    assert rep(start)[0]==start
    layer={start:1};tabs=[];stats=[]
    for _ in order:
        nxt=Counter();tab={};hist=Counter(len({image(s,k) for k in range(len(act))}) for s in layer)
        stats.append((sum(i*c for i,c in hist.items()),len(layer),dict(sorted(hist.items()))))
        for s,w in layer.items():
            d,bs=s;arcs=[]
            for z in range(N):
                if not d[0]>>z&1:continue
                t=trim(d[1:],[b[1:] for b in bs if b[0]>>z&1],True)
                if t is None:continue
                u,k=rep(t);arcs.append((z,u,k));nxt[u]+=w
            tab[s]=arcs
        tabs.append(tab);layer=nxt
    ref=direct(g,q);out=set();word=[0]*4
    def walk(i,s,back):
        if i==4:out.add(tuple(word));return
        for z,u,k in tabs[i][s]:
            word[order[i]]=I[back[z]];walk(i+1,u,tuple(back[j] for j in inv[k]))
    walk(0,start,tuple(range(N)));assert out==ref and len(ref)==sum(layer.values());return len(perms),stats,len(out)

if __name__=='__main__':
    for name,g in zip('AB',parents()):
        for o in [(0,1,2,3),(0,2,1,3)]:print(name,o,*run(g,o),flush=True)
