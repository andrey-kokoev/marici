"""Rebase weighted twin cells after every addition. Test whether more than
parent isomorphism can be forgotten by any per-parent two-stay update through n=8.
The lower-bound test is separate: enumerate labeled supports directly on each shape.
"""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from math import comb,prod
from ramsey_gain_antichain import independent,extend
from ramsey_singleton_destination_gate import graph_code


@lru_cache(None)
def rebase(sizes,g):
    # Equal open neighborhoods have no internal edges. Collapse, drop marks,
    # then allow every size-preserving permutation of the new cells.
    classes=defaultdict(list)
    for i,r in enumerate(g):classes[r].append(i)
    groups=list(classes.values());ws=[sum(sizes[j] for j in part) for part in groups]
    q=tuple(sum(1<<k for k,part in enumerate(groups) if r>>part[0]&1) for r in classes)
    parts=[[i for i,w in enumerate(ws) if w==a] for a in sorted(set(ws))]
    return tuple(sorted(ws)),graph_code(q,parts) if q else ()


def from_graph(g):return rebase((1,)*len(g),g)


@lru_cache(None)
def weighted_step(state):
    w,q=state; Is=independent(q);size=lambda m:sum(x for i,x in enumerate(w) if m>>i&1)
    a=max(map(size,Is));M=[m for m in Is if size(m)==a];out=Counter();work=0
    for p in Is:
        gain=int(any(not p&m for m in M));sites=[i for i in range(len(w)) if p>>i&1]
        for ns in product(*(range(1,w[i]+1) for i in sites)):
            choice=dict(zip(sites,ns));parts=[(i,b,z) for i,x in enumerate(w) for b,z in ((0,x-choice.get(i,0)),(1,choice.get(i,0))) if z];v=len(parts)
            child=tuple(sum(1<<j for j,(k,_,_) in enumerate(parts) if q[i]>>k&1)|(b<<v) for i,b,_ in parts)+(sum(b<<j for j,(_,b,_) in enumerate(parts)),)
            dest=rebase(tuple(z for _,_,z in parts)+(1,),child);out[gain,dest]+=prod(comb(w[i],n) for i,n in choice.items());work+=1
    return out,work


def exchange():
    g=(0,4,2);pop=Counter({(from_graph(g),2):1});named={(g,2):1}
    for depth in range(1,5):
        nxt=Counter();ref=Counter();next_named={};cost=[0,0]
        for (st,b),w in pop.items():
            out,work=weighted_step(st);cost[0]+=work;cost[1]+=sum(out.values())
            for (f,d),k in out.items():
                if b or f:nxt[d,b-1+f]+=w*k
        for (h,b),w in named.items():
            I=independent(h);a=max(map(int.bit_count,I));M=[m for m in I if m.bit_count()==a];local=Counter()
            for s in I:
                f=int(any(not s&m for m in M));hc=extend(h,s);d=from_graph(hc);local[f,d]+=1
                if b or f:next_named[hc,b-1+f]=w;ref[d,b-1+f]+=w
            assert local==weighted_step(from_graph(h))[0]
        assert ref==nxt;print('depth',depth,'source cell choices vs labeled choices (before budget filter)',cost,'next states/histories',len(nxt),sum(nxt.values()))
        named=next_named;pop=nxt


@lru_cache(None)
def arrows(g):
    I=independent(g);a=max(map(int.bit_count,I));M=[m for m in I if m.bit_count()==a];return a,tuple((s,int(any(not s&m for m in M))) for s in I)


def gate():
    # Independent catalogue generation, canonicalizing the full unweighted graph.
    level=[()];example=None
    for n in range(1,9):
        level=sorted({graph_code(extend(g,s)) for g in level for s in independent(g)});one=set();words={};hist=set()
        for g in level:
            a,R=arrows(g);src=a,len(R),sum(b for s,b in R);one.add(src);d=Counter();p=Counter()
            for s,b in R:
                _,children=arrows(extend(g,s));inc=sum(f for _,f in children);d[b,len(children)-inc,inc]+=1;p[b,0]+=len(children)-inc;p[b,1]+=inc
            k=src,tuple(p[i,j] for i in (0,1) for j in (0,1));h=tuple(sorted(d.items()));hist.add((src,h))
            if k in words:
                old=words[k];other=Counter(dict(old));z=next(t for t in sorted(d|other) if d[t]!=other[t]);example=k,z,other[z],d[z]
            words[k]=h
        assert len(hist)==len(level);print('n, shapes, one-step classes, two-word classes, destination classes',n,len(level),len(one),len(words),len(hist),flush=True)
    print('last word collision: (grade/total/increases, SS SI IS II), (gain,child stays,child gains), weights',example)

if __name__=='__main__':exchange();gate()
