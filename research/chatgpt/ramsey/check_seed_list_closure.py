"""Combine geometric pins with the [4,4] missing-edge rule. SAT only audits."""
from itertools import combinations
from collections import Counter
from check_mark_length_completion import V,setup,Solver,pair


def closure(pins,fours):
    known=pins.copy(); rounds=[]
    while True:
        add={}
        for row in fours:
            missing=[e for e in row if e not in known]
            vals={known[e] for e in row if e in known}
            assert missing or len(vals)==2
            if len(missing)==1 and len(vals)==1:
                b=not next(iter(vals));assert add.setdefault(missing[0],b)==b
        if not add:return known,rounds
        known.update(add);rounds.append(len(add))


def audit():
    sites,base,ordered,metric=setup(); outside=[u for u in sites if u not in V]
    spokes={pair(u,v) for u in outside for v in V}
    fours=[tuple(combinations(f,2)) for f in combinations(sites,4)]
    ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    for name,pins in [('copies',base),('ordered',ordered),('ordered+length',ordered|metric)]:
        known,rounds=closure(pins,fours)
        print(name,'initial seed edges',len(spokes & pins.keys()),'final',len(spokes & known.keys()),'round gains',rounds,'total',len(known))
    print('list size histogram',Counter(sum(pair(u,v) in known for v in V) for u in outside))
    for u in outside:
        print(tuple(map(int,u)),''.join(('R' if known[pair(u,v)] else 'B') if pair(u,v) in known else '?' for v in V))
    clauses=[[ids[e] if b else -ids[e]] for e,b in pins.items()]
    for row in fours:
        r=[ids[e] for e in row];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve(); model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    assert all((ids[e] in model)==b for e,b in known.items())
    from check_unmarked_support_reflections import axes,image
    # A single mirror sends (r(p),q) to (p,r(q)). Test covariance on seed lists only.
    for axis in axes:
        moved=[p for p in V if image(p,axis)!=p]; bad=[]
        for p,q in combinations(moved,2):
            e=pair(image(p,axis),q);g=pair(p,image(q,axis))
            if (ids[e] in model)!=(ids[g] in model):bad.append((e,g,ids[e] in model))
        print('axis',axis,'unequal mirror mates',len(bad),'first',bad[:1])

if __name__=='__main__':audit()
