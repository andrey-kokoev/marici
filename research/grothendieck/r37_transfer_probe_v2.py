from r37_seam_blade_holdout import *
from r37_future_equivalence import independent_sets,options,induce
from functools import lru_cache
tri=[r for r in combinations(range(9),3) if min(r[1]-r[0],r[2]-r[1])>=2]; ep=[(1<<i)|(1<<j) for i,j in P]; oldcan=lambda m:sum((len(r)+1)//2 for r in f'{m:09b}'.split('0'))
def repairs(rows):
    masks=[sum(1<<i for i in r) for r in rows];d=[]
    for u in range(32):
        f=511
        for i in range(5):
            if u>>i&1:f&=~masks[i]
        if u.bit_count()+oldcan(f)>=7:d.append(sum(1<<j for j,e in enumerate(ep) if u&e==e))
    opts=[k for k,(i,j) in enumerate(P) if not masks[i]&masks[j] and any(not q>>k&1 for q in d)]
    rep=[[],[]]
    for i,j in combinations(opts,2):
        c=1<<i|1<<j
        if all(c&q for q in d):rep[int(not(ep[i]&ep[j]))].append(c)
    return rep

def probe(rows,c,g,m):
    # Build only the old-site induced base: remove the seam edge, delete one port.
    old=graph(9,rows,c);old[g-1]&=~(1<<g);old[g]&=~(1<<(g-1));out=[]
    for i in range(5):
        if i in m:continue
        V=[k for k in range(14) if k!=9+i];a=induce(old,V);L=options(a)
        if not L:out.append((i,'no legal base/attachment'));continue
        live=0
        for s in L:live|=s
        units={q&live for q in independent_sets(a) if q.bit_count()==5 and (q&live).bit_count()==1};inc=sum(all(not(s&p and s&q) for s in L) for p,q in combinations(units,2));out.append((i,len(units),inc))
    return out

def run2():
    key=lambda rows:tuple(canon(rows));seen={key(tuple(r if k==i else s for k,s in enumerate(S))) for i in range(5) for r in tri};tested=matched=0;stats=Counter();bundles=Counter();sample=None
    for i,j in combinations(range(5),2):
     for x in tri:
      for y in tri:
        rows=tuple(x if k==i else y if k==j else s for k,s in enumerate(S));h=key(rows)
        if h in seen:continue
        seen.add(h);tested+=1;rs,rd=repairs(rows)
        if not rs or not rd:continue
        read=reader(rows);single={c:sum(read(c,g,m) for g in range(1,9) for m in one) for c in rs+rd}
        for c in rs:
         for d in rd:
            if single[c]!=single[d]:continue
            matched+=1;sep=next(((g,m) for g in range(1,9) for m in P if read(c,g,m)!=read(d,g,m)),None)
            if not sep:
                yes=sum(read(c,h,t) for h in range(1,9) for t in P);stats[bool(single[c]),bool(yes)]+=1
                if sample is None and yes:
                    hg,mt=next((h,t) for h in range(1,9) for t in P if read(c,h,t));sample=(rows,c,d,hg,mt,probe(rows,c,hg,mt),probe(rows,d,hg,mt))
                continue
            g,m=sep;pan=[[read(z,h,t) for h,t in panel] for z in (c,d)];print('locked',tested,matched,rows,c,d,'singleton totals',single[c],sep,[read(z,g,m) for z in (c,d)],flush=True)
            for z,R in zip((c,d),pan):assert R==[direct(rows,z,h,t) for h,t in panel]
            for p in permutations(range(5)):
             for flip in (0,1):
                rr=tuple(tuple(sorted(8-x if flip else x for x in rows[p[k]])) for k in range(5));rd2=reader(rr);t=tuple(sorted(p.index(i) for i in m));h=9-g if flip else g
                for z in (c,d):
                    zz=sum(1<<k for k,(i,j) in enumerate(P) if z>>P.index(tuple(sorted((p[i],p[j]))))&1);assert rd2(zz,h,t)==read(z,g,m)
            for z in (c,d):print('repair',[P[k] for k in range(10) if z>>k&1],'bundle probe',probe(rows,z,g,m))
            return
    print('no contrast',tested,matched,'(positive singleton,positive double)',stats,'secondary first jointly legal move',sample)
if __name__=='__main__':run2()
