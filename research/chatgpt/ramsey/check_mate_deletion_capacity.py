"""Delete each batch vertex, then measure capacity with the others fixed."""
from check_batch_a_capacity import A,capacity,hosts,Path,combinations,sys
for omit in (14,15,16):
    L=[v for v in range(17) if v!=omit];base=[{j for j,v in enumerate(L) if v in A[u]} for u in L];best=capacity(base,sys.argv[1]);maximum=max(w[0] for w in best.values());print('omit',omit,'maximum',maximum)
    if omit!=16:continue
    t=sum(1<<v for v in A[16]);pool=[r for r,w in best.items() if w[0]==maximum];d=min((r^t).bit_count() for r in pool)
    for r in pool:
        if (r^t).bit_count()!=d:continue
        n,ix,mp,extra=best[r];g=list(hosts(Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6'))[ix];v=next(v for v in extra if sum((g[v]>>w&1)<<i for i,w in enumerate(mp))==r);S=mp+extra
        for k,c in ((4,True),(5,False)):assert not any(all(bool(g[i]>>j&1)==c for i,j in combinations(q,2)) for q in combinations(S,k))
        print('flip',[i for i in L if (r^t)>>i&1],'host',ix,'map',mp+[v],'remaining',[w for w in extra if w!=v])
