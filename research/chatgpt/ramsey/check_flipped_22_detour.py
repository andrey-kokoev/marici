"""Delete d outside vertices from a flipped catalogue host, retain the 22,
and test unrestricted return to 41. Include legal bases not contained in a
legal 40. Optional argv[2]: deletion size (default 3)."""
from check_six_spoke_row_origins import h
from check_batch_a_capacity import hosts,Path,sys,subprocess,combinations
from check_turn_above_40 import Solver,bad_cliques
from collections import Counter
P=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(P));d=int(sys.argv[2]) if len(sys.argv)>2 else 3
r=subprocess.run([sys.argv[1],str(P)],input=' '.join(str(sum(1<<i for i in s)) for s in h),text=True,capture_output=True,check=True);assert len(r.stdout.splitlines())==4
for l in r.stdout.splitlines()[int(sys.argv[3]) if len(sys.argv)>3 else 0:]: 
    ix,*mp=map(int,l.split());g=G[ix].copy();a,b=mp[2],mp[21];C=set(mp);V=set(range(42));common=[v for v in V if g[a]&g[b]&1<<v];obs=[set(q)-C for q in combinations(common,3) if all(g[i]>>j&1 for i,j in combinations(q,2))];g[a]|=1<<b;g[b]|=1<<a
    old=[{v for v in V if w>>v&1} for w in g];quads=[(q,q[1] in old[q[0]]) for q in bad_cliques(old,4)];stats=Counter()
    for cut in combinations(sorted(V-C),d):
        if not all(set(cut)&t for t in obs):continue
        S=sorted(V-set(cut));n=len(S);idx={v:i for i,v in enumerate(S)};base=[{idx[v] for v in old[u] if v in idx} for u in S];cs=[[(-1 if col else 1)*(idx[v]+1) for v in q] for q,col in quads if set(q).isdisjoint(cut)]
        candidates=[]
        with Solver(name='cadical195',bootstrap_with=cs) as sol:
            while sol.solve():
                m=sol.get_model();assert len(m)==n;candidates.append({i-1 for i in m if i>0});sol.add_clause([-i for i in m])
        # Any extension must use these base rows; repetitions allowed. Check
        # both colors for each new link and all cliques involving >=2 new points.
        from itertools import combinations_with_replacement,product
        stats['legal bases']+=1;hit=False
        # Check only mixed cliques not tested by the single-row clauses.
        from functools import lru_cache
        @lru_cache(None)
        def forbidden(side,needed,on):
            return any(all((j in base[i])==on for i,j in combinations(q,2)) for q in combinations(side,needed))
        for rs in combinations_with_replacement(candidates,41-n):
            for bits in product((False,True),repeat=(41-n)*(40-n)//2):
                internal=dict(zip(combinations(range(len(rs)),2),bits));ok=True
                for k in range(2,min(5,len(rs))+1):
                    for group in combinations(range(len(rs)),k):
                        on=internal[group[:2]]
                        if any(internal[e]!=on for e in combinations(group,2)):continue
                        side=set.intersection(*(rs[i] if on else set(range(n))-rs[i] for i in group));
                        if forbidden(tuple(sorted(side)),5-k,on):ok=False;break
                    if not ok:break
                if not ok:continue
                H=[z.copy() for z in base]+[s.copy() for s in rs]
                for j,s in enumerate(rs,n):
                    for i in s:H[i].add(j)
                for (i,j),on in zip(combinations(range(n,41),2),bits):
                    if on:H[i].add(j);H[j].add(i)
                if next(bad_cliques(H,5),None) is None:
                    hit=True;print('WITNESS',ix,'map',mp,'cut',cut,'new rows',[[S[i] for i in sorted(s)] for s in rs],'new links',bits,flush=True);break
            if hit:break
        if hit:stats['admit 41']+=1
    print('host',ix,'edge',a,b,stats,flush=True)
