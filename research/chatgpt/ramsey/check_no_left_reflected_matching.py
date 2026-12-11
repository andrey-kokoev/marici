"""Check the matching between reflected Q,N and reflected Q,R in +++ cuts."""
from itertools import product
from check_no_left_top_signs import data,combinations,pivot
from pysat.solvers import Solver

D,F,E,W,T=11,14,9,16,17

def solver(ns,t):
    ids={e:i for i,e in enumerate(t,1)};cs=[[ids[e]*(3-2*b)] for e,b in t.items() if b and e!=pivot]
    for q in combinations(ns,4):
        vs=[ids[e] for e in combinations(q,2) if e!=pivot];cs.extend((vs,[-x for x in vs]))
    return Solver(name='g4',bootstrap_with=cs),ids

def check(ns,t):
    sat,ids=solver(ns,t)
    with sat:
        assert sat.solve();assert all(not sat.solve(assumptions=[-ids[edge]]) for edge in ((E,W),(E,T)))
        states={v for v in product((1,-1),repeat=4) if sat.solve(assumptions=[s*ids[e] for s,e in zip(v,((D,W),(D,T),(F,W),(F,T)))])}
    for e in ((E,D),(E,F),(W,T)):assert t[e]==1
    for q,apex in [((0,D,F,T),T),((4,D,F,W),W)]:assert all(t[e]==2 for e in combinations(q,2) if e not in ((D,apex),(F,apex)))
    return states

def run():
    rows=[(i,ns,t) for i,(ns,t) in enumerate(data()) if all(t[1,h]==1 for h in (10,11,14))];ns=sorted(set.intersection(*(set(ns) for _,ns,_ in rows)));t={e:next(iter(z)) if len(z:={v[e] for _,_,v in rows})==1 else 0 for e in combinations(ns,2)};both={(1,-1,-1,1),(-1,1,1,-1)};assert check(ns,t)==both
    for i,ns,t in rows:assert check(ns,t)==(both if i!=15 else {(-1,1,1,-1)})
    print('Both matchings on common facts; both in ten classes; one at the contact.')
def check_negative():
    expected={'++-':{'--++-'},'-++':{'+-++-'},'+--':{'+-++-'},'+-+':{'+-++-','+--++','+--+-'}}
    count=0
    for i,(ns,t) in enumerate(data()):
        pattern=''.join('+' if t[1,x]==1 else '-' for x in (10,11,14))
        if pattern=='+++':continue
        w=W if W in ns else 10  # At k=1/2, W=d(P).
        sat,ids=solver(ns,t)
        with sat:
            es=[tuple(sorted(e)) for e in ((D,w),(D,T),(F,w),(F,T),(E,T))]
            states={''.join(s) for s in product('+-',repeat=5) if sat.solve(assumptions=[ids[e]*(1 if b=='+' else -1) for b,e in zip(s,es)])}
            assert states==expected[pattern];count+=1;print(i,pattern,sorted(states))
            if pattern=='+-+':
                for e in ((E,F),(E,W),(W,T),(F,T)):assert not sat.solve(assumptions=[-ids[e]])
    assert count==5

if __name__=='__main__':run();check_negative()
