"""Hold every positive contact of the failed entry rule. Classify completions
on the 14 still unselected vertices, with no catalogue or degree bound."""
from itertools import combinations
from collections import Counter
from check_cross_route_return import initial_pair,two_arm_step,run
p,_=two_arm_step(initial_pair());S=set(range(5));T=set(range(5,8));A=S|T;V=set(range(24))
for via in ((3,5),(4,4)):
    _,m,_=run(p,(0,1),via);g=[{j for j in V if j!=i and m[tuple(sorted((i,j)))]} for i in range(24)];sq={v for v in V-A if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v])};fixed=A|sq;free=sorted(V-fixed)
    quads=list(combinations(sorted(V),4));assert not any(all(m[e] for e in combinations(q,2)) for q in quads)
    clauses=[sum(1<<free.index(v) for v in q) for q in quads if fixed.isdisjoint(q) and not any(m[e] for e in combinations(q,2))];valid={s for s in range(1<<len(free)) if all(s&c for c in clauses)};minimal=[s for s in valid if not any(s^(1<<j) in valid for j in range(len(free)) if s>>j&1)];k=min(map(int.bit_count,minimal));best=[s for s in sorted(minimal) if s.bit_count()==k];decode=lambda s:[v for j,v in enumerate(free) if s>>j&1];print(via,'completions',len(valid),'inclusion-minimal by size',sorted(Counter(s.bit_count() for s in minimal).items()),'fewest',k,'count',len(best));print('shared by minimum',[v for j,v in enumerate(free) if all(s>>j&1 for s in best)],'example',decode(best[0]));print('unconditional forced',[v for j,v in enumerate(free) if all(s>>j&1 for s in valid)])
    # Reverse readout: can an existing vertex supply all extra first marks by copying its row?
    for mode in ['first','second']:
        candidates=[]
        for u in sorted(V):
            W=(g[u] if mode=='first' else V-g[u]-{u})&set(free);s=sum(1<<free.index(v) for v in W)
            if s in valid:candidates.append((u,len(W),s in best))
        print(mode,'copies (source,extra,is minimum)',candidates)
