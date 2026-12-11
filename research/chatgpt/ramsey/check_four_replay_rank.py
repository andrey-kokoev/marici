"""Enumerate six internal bits; rank exact four-way replays by total defaults."""
from itertools import combinations
from collections import Counter
from check_batch_a_next_rows import legal,g
from ramsey_batch_links import wire_footprints

base=set(range(14));tail=range(14,18);edges=list(combinations(tail,2));summary=Counter()
for r in sorted(legal):
    fixed=[s&base for s in g]+[{v for v in base if r>>v&1}];ref=sum(1<<i for i,(u,v) in enumerate(edges) if (v in g[u] if v<17 else r>>u&1));cache={};scores={};nl=0
    raw,_=wire_footprints(fixed[:14],fixed[14:],(4,5));orig=sum(1<<i for i,(u,v) in enumerate(edges) if v in raw[u]);clauses=[]
    for k,b in ((4,True),(5,False)):
        for q in combinations(range(18),k):
            es=list(combinations(q,2));
            if all((u in fixed[v])==b for u,v in es if u<14):clauses.append((sum(1<<edges.index(e) for e in es if e[0]>=14),b))
    for x in range(64):
        if any((x&t==t if b else x&t==0) for t,b in clauses):continue
        nl+=1;score=0
        for keep in tail:
            incident=sum(1<<i for i,e in enumerate(edges) if keep in e);key=keep,x&incident
            if key not in cache:
                order=[*range(14),keep]+[v for v in tail if v!=keep];B=fixed[:14];src=[s|({14} if i in fixed[keep] else set()) for i,s in enumerate(B)]+[fixed[keep]]
                rows=[fixed[v]|({14} if x>>edges.index(tuple(sorted((keep,v))))&1 else set()) for v in order[15:]]
                try:
                    out,tr=wire_footprints(src,rows,(4,5));actual=sum(1<<i for i,(u,v) in enumerate(edges) if order.index(v) in out[order.index(u)]);cache[key]=actual,len(tr.defaults)
                except ValueError:cache[key]=None
            z=cache[key]
            if z is None or z[0]!=x:break
            score+=z[1]
        else:scores[x]=score
    winners=[x for x,s in scores.items() if s==min(scores.values())];tag='no survivor' if not winners else 'wrong' if ref not in winners else 'tie' if len(winners)>1 else 'unique';summary[ref==orig,tag]+=1
    print(r,'old exact',ref==orig,'legal',nl,'survivors',scores,'ref',ref,'result',tag)
print(summary)
