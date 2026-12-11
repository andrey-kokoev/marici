"""Forget all links not incident to retained roles, and test uniqueness
under the two old Ramsey conditions. Count distinct completions up to a cap.
SAT clauses use only pins and clique sizes, not missing old edge values."""
from check_release_shadow_triangles import run,K
from pysat.solvers import Solver

g=run((4,4),False);truth=lambda e:e[1] in g[e[0]]
def audit(roles):
    es=list(K(range(28),2));v={e:i for i,e in enumerate((e for e in es if not set(e)&roles),1)};cs=[]
    for n,k,b in [(24,4,True),(28,5,True),(28,5,False)]:
        for q in K(range(n),k):
            if k==5 and b and q[-1]<24:continue
            edges=list(K(q,2));
            if all(truth(e)==b for e in edges if e not in v):cs.append([(-1 if b else 1)*v[e] for e in edges if e in v])
    assigned=set();rounds=[]
    while True:
        live=[set(c)-{-i for i in assigned} for c in cs if assigned.isdisjoint(c)];assert all(live);new={next(iter(c)) for c in live if len(c)==1}-assigned
        if not new:break
        assigned|=new;rounds.append(len(new))
    print('unit waves',rounds,'remaining',len(v)-len(assigned),flush=True)
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        assert s.solve();fixed={e for e,i in v.items() if not s.solve(assumptions=[-i if truth(e) else i])};print('roles',sorted(roles),'unknown',len(v),'forced',len(fixed),'nonforced among shadow',[(e,truth(e)) for e in K((5,6,8,10,14,15),2) if e in v and e not in fixed]);return v.keys()-fixed
if __name__=='__main__':
    assert not audit({12,14,*range(18,28)})
    from check_release_shadow_triangles import problem, CardEnc,EncType
    perm=lambda i:{8:15,15:8}.get(i,i);h=[{perm(j) for j in g[perm(i)]} for i in range(28)]
    assert all(h[i]==g[i] for i in {3,12,14,18,19,*range(24,28)})
    X={0,1,2,3,4,5,7,8,9,10,11,13,16,21,22,23,24}
    for G,result in [(g,True),(h,False)]:
        F=set.intersection(*G[24:]);assert F-X=={6,18,19,20}
        for k in (1,2):
            s,v=problem(G,k)
            with s:
                if k==2:s.append_formula(CardEnc.atmost([-v[i,29] for i in F],5,top_id=max(v.values()),encoding=EncType.seqcounter).clauses)
                assert s.solve(assumptions=[v[i,28]*(1 if i in X else -1) for i in range(28)])==(k==1 or result)
        print('same labeled row legal, admits cost-five companion:',result)
