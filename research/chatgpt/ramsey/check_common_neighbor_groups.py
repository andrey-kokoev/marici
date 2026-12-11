"""Test small common-neighbor sets, not entire candidate rows. No SAT in deductions."""
from itertools import combinations
from check_common_neighbor_bounds import derive,V,setup,pair,predict


def groups(u,v,c,b,sites,k):
    row=lambda w:(k.get(pair(w,u)),k.get(pair(w,v)))
    certain={w for w in sites if w not in (u,v) and row(w)==(b,b)}
    others=[w for w in sites if w not in (u,v) and w not in certain and (not b) not in row(w)]
    n=(3 if c==b else 4)-len(certain)
    if not 0<=n<=len(others):return
    for more in combinations(others,n):
        W=certain.union(more);known=lambda e:k.get(pair(*e))==b
        if c==b and any(map(known,combinations(W,2))):continue
        if c!=b and any(all(map(known,combinations(t,2))) for t in combinations(W,3)):continue
        yield W


def step(sites,k):
    adds={};cert={}
    def add(e,b,why):
        if e in k:assert k[e]==b;return
        assert adds.setdefault(e,b)==b;cert.setdefault(e,why)
    for u,v in combinations(sites,2):
        e=pair(u,v);cases={}
        for c in (True,False):
            if e in k and k[e]!=c:continue
            g={b:list(groups(u,v,c,b,sites,k)) for b in (True,False)}
            if all(g.values()):cases[c]=g
        assert cases
        if len(cases)==1:add(e,next(iter(cases)),(e,'pair type'))
        for b in (True,False):
            ws=[W for g in cases.values() for W in g[b]];always=set.intersection(*ws);ever=set.union(*ws)
            for w in sites:
                if w in e:continue
                f,h=pair(u,w),pair(v,w);why=(e,b,w,len(ws))
                if w in always:add(f,b,why);add(h,b,why)
                if w not in ever:
                    if k.get(f)==b:add(h,not b,why)
                    if k.get(h)==b:add(f,not b,why)
    return adds,cert


if __name__=='__main__':
    sites,_,o,m=setup();s=o|m|predict(V,0);k,_=derive(sites,s);initial=k.copy()
    while True:
        adds,cert=step(sites,k);print('group deductions:',len(adds))
        if not adds:break
        print('first witness:',next(iter(cert.items())));k,rounds=derive(sites,k|adds);print('known:',len(k))
    print('seed entries:',sum(pair(u,v) in k for u in V for v in sites if v not in V))
    from check_mark_length_completion import Solver
    ids={e:i for i,e in enumerate(combinations(sites,2),1)};clauses=[[ids[e] if b else -ids[e]] for e,b in s.items()]
    for four in combinations(sites,4):
        r=[ids[e] for e in combinations(four,2)];clauses.extend([r,[-x for x in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as sat:
        assert sat.solve();model=set(sat.get_model());assert all((ids[e] in model)==b for e,b in k.items())
