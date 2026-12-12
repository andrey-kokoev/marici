"""Look for the same near-clique in every model of either counterexample premise."""
from itertools import combinations
from check_separator_support_edges import audit


def probe(s,h,support,sep,flip,b,var,triangle,mark,cs):
    w,=(v for v in support if set(mark)<=h[v]);edge=lambda v,u:tuple(sorted((v,u)))
    anchor=[(1 if u in h[v] else -1)*var[edge(v,u)] for v in support for u in (17,18,sep)]
    V=sorted({v for pair in var for v in pair});good=[]
    for t in (b,20):
        pins=triangle+anchor+[var[t,21]];assert s.solve(assumptions=pins)
        model=set(s.get_model());forced={e:(i in model) for e,i in var.items() if not s.solve(assumptions=pins+[-i if i in model else i])}
        def color(e):return forced.get(e) if e in var else e[1] in h[e[0]]
        out=[]
        for u,size,c in [(flip,4,True),(20,5,False)]:
            bad=edge(w,u);assert forced[bad]!=c
            patterns=[]
            for rest in combinations(set(V)-{w,u},size-2):
                es=set(combinations(sorted((w,u)+rest),2))-{bad}
                if all(color(e)==c for e in es):patterns.append(sorted(rest))
            out.append(patterns)
        assert [7,20] in out[0] and [5,12,22] in out[1]
        # Control: remove both closing clauses. Can the remaining constraints
        # alone force all other links in the first (N-five) witness?
        qs=[({w,20,5,12,22},False),({w,flip,7,20},True)]
        from pysat.solvers import Solver
        def clause(q,c):return frozenset((-1 if c else 1)*var[e] for e in combinations(sorted(q),2) if e in var)
        removed={clause(q,c) for q,c in qs};assert removed<=set(map(frozenset,cs))
        with Solver(bootstrap_with=[cl for cl in cs if frozenset(cl) not in removed]) as control:
            assert control.solve(assumptions=pins)
            nf=[e for e in combinations(sorted(qs[0][0]),2) if e!=edge(w,20) and e in var and control.solve(assumptions=pins+[var[e]])]
            assert not nf
        good.append(out)
    print(mark,'witness',w,'common blockers',good)
    return good

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):audit((i,j),True,probe)
