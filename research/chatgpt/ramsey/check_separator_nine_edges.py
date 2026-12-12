"""Factor the nine edge deductions into a common premise plus unit clique deductions."""
from itertools import combinations
from pysat.solvers import Solver
from check_separator_support_edges import audit


def probe(s,h,support,sep,flip,b,var,triangle,mark,cs):
    w,=(v for v in support if set(mark)<=h[v]);edge=lambda i,j:tuple(sorted((i,j)))
    rev={k:e for e,k in var.items()};anchor=[(1 if z in h[v] else -1)*var[edge(v,z)] for v in support for z in (17,18,sep)]
    Q={w,20,5,12,22};T={w,flip,7,20};drop={frozenset((-1 if col else 1)*var[e] for e in combinations(sorted(q),2) if e in var) for q,col in [(Q,False),(T,True)]};base=[c for c in cs if frozenset(c) not in drop];assert len(cs)-len(base)==2
    targets={-var[e] for e in combinations(sorted(Q),2) if e in var and e!=edge(w,20)}
    def show(ls):return [(rev[abs(l)],'Y' if l>0 else 'N') for l in sorted(ls,key=abs)]
    def units(pins):
        facts=set(pins)
        while True:
            up=set()
            for c in base:
                if any(l in facts for l in c):continue
                r=[l for l in c if -l not in facts]
                assert r
                if len(r)==1:up.add(r[0])
            if not up:return facts
            facts.update(up)
    cases=[triangle+anchor+[var[t,21]] for t in (b,20)];u=[units(p) for p in cases];common=None
    for p in cases:
        with Solver(bootstrap_with=base) as solver:
            assert solver.solve(assumptions=p);model=solver.get_model();forced={l for l in model if not solver.solve(assumptions=p+[-l])};common=forced if common is None else common&forced
    first,=(v for v in support if len(h[v]&{5,6,7})==1)
    second,=(v for v in support if 6 in h[v] and mark[0] not in h[v]);assert (first,second)==(12,15)
    bridges=[var[mark[1],22],var[first,21],var[second,22]]
    assert targets<=common and set(bridges)<=common and all(targets<=units(p+bridges) for p in cases)
    from check_separator_corner import refute
    depths=[[refute(base,set(p)|{-l}) for l in bridges] for p in cases]
    assert depths==[[2,1,2],[1,1,1]]
    print(mark,'one-edge test depths',depths)
    if mark==(0,1):print('targets',show(targets),'unit-only', [show(targets&f) for f in u])
    # Use a fresh propagation-only solver for each premise. No learned clauses from necessity tests.
    with Solver(bootstrap_with=base) as prop:
        for k in range(4):
            sols=[]
            for add in combinations(sorted(common-targets-set.intersection(*u),key=abs),k):
                if all(targets<=set(prop.propagate(assumptions=p+list(add))[1])|f for p,f in zip(cases,u)):sols.append(add)
            if sols:
                print(mark,'smallest extra sets',len(sols),'example',show(sols[0]));assert all(targets<=units(p+list(sols[0])) for p in cases);return sols
    print(mark,'none')

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):audit((i,j),True,probe)
