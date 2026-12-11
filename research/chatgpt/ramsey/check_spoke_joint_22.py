"""Read complete order-22 extensions of the marked 16 and replay the six
old footprints together. Normalize tail labels by their old-contact masks."""
from check_joint_spoke_write import base,G,res,V,mask,best,T,mut
from ramsey_batch_links import wire_footprints
from itertools import combinations
from collections import Counter
forms=Counter();hosts=set();keys={k for k,n in best.items() if n==22};d=lambda k:(k[0]^mask(T[0])).bit_count()+(k[1]^mask(T[1])).bit_count()+(k[2]!=mut);ab={k for k in keys if d(k)==min(map(d,keys))}
for line in res.stdout.splitlines():
    ix,*mp=map(int,line.split());g=G[ix];
    def add(v,S):return not any(g[i]>>j&g[i]>>k&g[j]>>k&1 for i,j,k in combinations([w for w in S if g[v]>>w&1],3))
    cand=[v for v in set(range(42))-set(mp) if add(v,mp)]
    for ext in combinations(cand,6):
        if not all(add(v,mp+list(ext[:j])) for j,v in enumerate(ext)):continue
        R=sorted((mask(i for i,w in enumerate(mp) if g[v]>>w&1),v) for v in ext);rr,vs=zip(*R);assert len(set(rr))==6
        edges=tuple(bool(g[v]>>w&1) for v,w in combinations(vs,2));forms[rr,edges]+=1;hosts.add(ix)
        assert ab<={(rr[i],rr[j],bool(g[vs[i]]>>vs[j]&1)) for i in range(6) for j in range(6) if i!=j}
print('hosts',sorted(hosts),'forms',len(forms),'occurrences',sum(forms.values()))
for (rr,edges),copies in forms.items():
    rows=[{i for i in V if r>>i&1} for r in rr];h,tr=wire_footprints(base,rows,(4,5));es=list(combinations(range(16,22),2));print('masks',rr,'target first',[e for e,c in zip(es,edges) if c]);print('writer differences',[e for e,c in zip(es,edges) if (e[1] in h[e[0]])!=c],'forced/copied/default',len(tr.forced),len(tr.copies),len(tr.defaults));
    cs=[]
    for k,b in [(4,True),(5,False)]:
        for q in combinations(range(22),k):
            pairs=list(combinations(q,2))
            if all((j in h[i])==b for i,j in pairs if i<16):cs.append((sum(1<<es.index(e) for e in pairs if e[0]>=16),b))
    ok=[s for s in range(1<<15) if all((s&t!=t if b else s&t!=0) for t,b in cs)];forced=[e for i,e in enumerate(es) if len({s>>i&1 for s in ok})==1];print('legal wirings',len(ok),'common links',len(forced),'free',[e for e in es if e not in forced])
