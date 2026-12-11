"""Exact batch capacity when all new rows keep the same entry contacts.
Allow repeated rows; a common first triangle forces all new links second.
"""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from check_cross_route_return import initial_pair,two_arm_step,run
p,_=two_arm_step(initial_pair());S=set(range(5));T=set(range(5,8));A=S|T;V=set(range(24));mask=lambda s:sum(1<<i for i in s)
for via in ((3,5),(4,4)):
    _,m,_=run(p,(0,1),via);g=[{j for j in V if j!=i and m[tuple(sorted((i,j)))]} for i in range(24)];F=A|{v for v in V-A if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v])};free=V-F
    witness=next(q for q in combinations(sorted(F),3) if all(m[e] for e in combinations(q,2)));print('via',via,'first triangle',witness)
    obs={k:[mask(q) for q in combinations(sorted(free),k) if all(not m[e] for e in combinations(q,2))] for k in range(1,5)}
    def safe(s,n):return not any(s&t==t for t in obs[5-n])
    pools={'minimum':[mask(free-set(q)) for q in combinations(sorted(free),4) if safe(mask(free-set(q)),1)],'copy':sorted({mask(free-g[u]) for u in F})}
    for label,L in pools.items():
        top=[1]*len(L);parts=[((i,),s) for i,s in enumerate(L)]; witness=None
        for n in range(2,5):
            prev={t for t,s in parts};nxt=[]
            for t,s in parts:
                for j in range(t[-1],len(L)):
                    u=t+(j,);common=s&L[j]
                    if safe(common,n) and all(w in prev for w in combinations(u,n-1)):
                        nxt.append((u,common));witness=u
                        for i in u:top[i]=n
            parts=nxt
        print(label,'max order by first row',sorted(Counter(24+n for n in top).items()),'witness extra first contacts',[[v for v in sorted(free) if not L[i]>>v&1] for i in witness] if witness else None)
