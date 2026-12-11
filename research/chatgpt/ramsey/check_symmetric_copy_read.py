"""Symmetric pair test from reflection provenance. SAT only in the final audit."""
from itertools import combinations
from check_relocated_root_row import join, foot, active, det, delta, dot, edge


from reflected_pair_evidence import Construction


def reader(seed):
    direction=delta(seed[1],seed[0]); copies=[seed]
    for k in range(1,5):
        m=join(seed[k],seed[(k+1)%5]); copies.append(tuple(tuple(2*a-b for a,b in zip(foot(x,m),x)) for x in seed))
    construction=Construction(seed)
    # Single-frame baseline only. Use construction.pair(u,v) for the full evidence.
    origin={p:construction.primary_role(p) for p in construction.live}
    known={edge(c[i],c[j]):active(i,j) for c in copies for i,j in combinations(range(5),2)}
    def directed(u,v):
        i,_=origin[u];j,k=origin[v]; moved=copies[k][i];d=delta(moved,u)
        if moved==u:return active(i,j)
        if det(direction,d):return det(direction,delta(v,moved))==0
        return 0<dot(delta(v,u),d)<dot(d,d)
    def read(u,v):
        if edge(u,v) in known:return known[edge(u,v)]
        if origin[v]<origin[u]:u,v=v,u
        return directed(u,v)
    return origin,known,directed,read


def audit():
    from check_mark_length_completion import V,setup,Solver
    sites,base,ordered,metric=setup(); pairs=list(combinations(sites,2)); ids={e:i+1 for i,e in enumerate(pairs)}
    origin,known,directed,read=reader(V); assert known==base and set(origin)==set(sites)
    raw={e:read(*e) for e in pairs}; assert all(b==read(*e[::-1]) for e,b in raw.items())
    pins=ordered|metric; clauses=[[ids[e] if b else -ids[e]] for e,b in pins.items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-x for x in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();m=set(s.get_model());s.add_clause([-i for i in m]);assert not s.solve()
    truth={e:i in m for e,i in ids.items()}; bad=[e for e in pairs if raw[e]!=truth[e]]
    print('correct',len(pairs)-len(bad),'/',len(pairs),'root errors',sum(V[0] in e for e in bad))
    challenge=edge(V[1],(2,3));print('tip challenge:',raw[challenge],truth[challenge]);
    print('bad even when both directions agree:',next(e for e in bad if directed(*e)==directed(*e[::-1])))
    free=[e for e in pairs if e not in pins and V[0] not in e];print('not already pinned or in root row:',sum(raw[e]==truth[e] for e in free),'/',len(free))
    for target in [True,False]:
        witness=next((f for f in combinations(sites,4) if all(raw[e]==target for e in combinations(f,2))),None)
        print('four',target, witness)
    for b in (False,True):
        e=next((e for e in free if truth[e]==b and not directed(*e) and not directed(*e[::-1])),None)
        print('both blue, required',b,e)

if __name__=='__main__':audit()
