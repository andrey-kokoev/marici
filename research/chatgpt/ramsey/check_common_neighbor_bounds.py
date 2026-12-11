"""No row enumeration. Bound common neighbors with partial rows; if a bound
is tight, impose its consequence on each possible witness separately."""
from itertools import combinations
from check_mark_length_completion import setup,V,pair
from check_relocated_root_row import predict


def derive(sites,source):
    pins=source.copy(); edges=list(combinations(sites,2)); forbidden=set(); rounds=[]
    def set_edge(e,b):assert pins.setdefault(e,b)==b
    def lit(e,b):return pins.get(e)==b
    while True:
        before=len(pins),len(forbidden)
        for u in sites:
            row=[pair(u,v) for v in sites if u!=v]; unknown=[e for e in row if e not in pins];need=8-sum(lit(e,True) for e in row)
            assert 0<=need<=len(unknown)
            if need in (0,len(unknown)):
                for e in unknown:set_edge(e,need!=0)
        for e in edges:
            u,v=e;paths=[(pair(u,w),pair(v,w)) for w in sites if w not in e]
            # Both complementary relations have parameters (8,3,4).
            for b in (True,False):
                certain=[p for p in paths if all(lit(f,b) for f in p)]
                possible=[p for p in paths if not any(lit(f,not b) for f in p) and (frozenset(p),b) not in forbidden]
                opts=[c for c in (True,False) if e not in pins or lit(e,c)]
                opts=[c for c in opts if len(certain)<=(3 if c==b else 4)<=len(possible)]
                assert opts
                if len(opts)==1:
                    c,=opts;set_edge(e,c);n=3 if c==b else 4
                    if n==len(possible):
                        for p in possible:
                            for f in p:set_edge(f,b)
                    if n==len(certain):
                        for p in possible:
                            if p not in certain:forbidden.add((frozenset(p),b))
                if lit(e,b): # common neighbors of color b cannot have a b-edge
                    for (f,g),(h,i) in combinations(certain,2):
                        w=next(x for x in f if x!=u);z=next(x for x in h if x!=u);set_edge(pair(w,z),not b)
        for fs,b in forbidden:
            f,g=fs
            if lit(f,b):set_edge(g,not b)
            if lit(g,b):set_edge(f,not b)
        if before==(len(pins),len(forbidden)):return pins,rounds
        rounds.append(len(pins))

if __name__=='__main__':
    sites,_,o,m=setup();start=o|m|predict(V,0);known,rounds=derive(sites,start)
    spokes={pair(u,v) for u in V for v in sites if v not in V};print('start, rounds:',len(start),rounds,'seed entries:',len(spokes&known.keys()))
    root=V[0];N=[v for v in sites if v!=root and known[pair(root,v)]]
    for u in sites:
        if u==root:continue
        assert len(N)==8
        if all(pair(u,w) in known for w in N if w!=u):print('resolved root overlap',u,[w for w in N if w!=u and known[pair(u,w)]])
    from check_mark_length_completion import Solver
    ids={e:k for k,e in enumerate(combinations(sites,2),1)};clauses=[[ids[e] if b else -ids[e]] for e,b in start.items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());assert all((ids[e] in model)==b for e,b in known.items());s.add_clause([-k for k in model]);assert not s.solve()
