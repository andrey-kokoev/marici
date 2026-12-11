"""Compare two-row compatibility languages on the untouched 28. A language
contains old footprints (not the mutual bit). Intersect before testing any
third-row constraint. Control: 31 verdicts from full graph fifth-clique test."""
from itertools import combinations as K
from collections import defaultdict,Counter
from check_spoke_five_release_records import run,enum

g=run((3,5),False);V=set(range(28));F=set.intersection(*g[24:]);X=enum(g,F,6,[]);Y=enum(g,F,7,[25]);L=enum(g,set(),0,[]);assert len(L)==3570;FULL=(1<<len(L))-1
bits={i:sum(1<<j for j,r in enumerate(L) if i in r) for i in V};side=lambda r,b:r if b else V-r
blocked={};trip={};edges={}
for b in (False,True):
    mono=lambda q:all((j in g[i])==b for i,j in K(q,2));tr={};es={}
    for k,d in [(2,es),(3,tr)]:
        for q in K(sorted(V),k):
            if mono(q):
                w=FULL
                for i in q:w &=bits[i] if b else FULL^bits[i]
                d[frozenset(q)]=w
    trip[b]=tr;edges[b]=es
    for r in set(X+Y):
        w=0
        for t,c in tr.items():
            if t<=side(r,b):w|=c
        blocked[r,b]=w
lang=lambda r:FULL^(blocked[r,False]&blocked[r,True]);S=defaultdict(list)
for y in Y:S[tuple(sorted(F-y))].append(y)
I={r:i for i,r in enumerate(L)};poolY=sum(1<<I[y] for y in Y)
resp=defaultdict(dict)
for D,ys in sorted(S.items()):
    union=0;inter=FULL;counts=Counter();xs=set();individual=[];samecost=set();yoptions=set()
    for y in ys:
        q=lang(y);yoptions.update(tuple(sorted(F-z)) for z in Y if q&(1<<I[z]));union|=q;inter&=q;individual.append(q.bit_count())
        for x in X:
            w=lang(x)&q
            for b in (False,True):
                share=side(x,b)&side(y,b)
                if any(t<=share for t in trip[b]):continue
                ok=0
                for a in (False,True):
                    for c in (False,True):
                        z=FULL^(blocked[x,a]|blocked[y,c]);
                        if a==b==c:
                            for e,t in edges[b].items():
                                if e<=share:z &=FULL^t
                        ok|=z
                counts[bool(w),bool(ok)]+=1
                if w:xs.add(x)
                if ok&poolY:samecost.add(x)
                resp[D][x]=resp[D].get(x,0)|ok
    print('other seven-cost switched masks',sorted(yoptions),'first rows with another such companion',len(samecost));print(D,'language size range',min(individual),max(individual),'common/union',inter.bit_count(),union.bit_count(),'X passing pairwise',len(xs),'pairwise/full',counts,flush=True)
star=(5,7,8,12,21,22,23);rescue=0;nextra=0
for x,w in resp[star].items():
    if w and not any(R.get(x,0) for D,R in resp.items() if D!=star):rescue|=w;nextra+=1
badys=[y for y in Y if tuple(sorted(F-y))!=star];print('rescue compatible with nonstar Y count',sum((lang(y)&rescue).bit_count() for y in badys));
for b in (False,True):
    shared=set.intersection(*(set(side(r,b)) for r in badys+[r for r in L if rescue&(1<<I[r]) ]));print('uniform blocking triangles',b,[tuple(sorted(t)) for t in trip[b] if t<=shared][:8]);
foot=[r for r in L if rescue&(1<<I[r])];print('exclusive first rows',nextra,'rescue footprints',len(foot),'universal first',sorted(set.intersection(*map(set,foot))),'universal second',sorted(V-set.union(*map(set,foot))),'batch words',Counter(tuple(int(i in r) for i in range(24,28)) for r in foot))
