"""Conditional rigidity of order-24 completions of the two prepared prefixes.
Independent of the final writer. Negate only its partial chart, up to names;
no completed row or clique-catalogue entry is an input to the certificate.
"""
from itertools import combinations, permutations
from pathlib import Path
from check_finish_edge_bound import verify
from check_pivot_reservation_write import chart_pins
from check_companion_side_growth import constraints,implications
from check_seed_finish import seed_chart
from test_seed_finish import prepared
from ramsey_forward_constructor import forward_stages


def escape_formula(g,chart):
    n=len(g);V,f=chart_pins(g,chart);assert V.stop==24
    old={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    E=[e for e in combinations(V,2) if e not in old];ids={e:i for i,e in enumerate(E,1)}
    clauses=[tuple(ids[e] if val else -ids[e] for e,val in cl) for cl,_ in constraints(V,old)]
    pins=[(a,b,v) for (a,b),v in f.items() if b>=n]
    assert all(a<n for a,b,v in pins)  # in particular no new-new link prescribed
    # Vertex names, not colorings, are permuted. For each naming require
    # that at least one pin is false. A solution would evade every naming.
    for perm in permutations(V[n:]):
        clauses.append(tuple((-1 if val else 1)*ids[a,perm[b-n]] for a,b,val in pins))
    return clauses


def pinned_completions(g,chart):
    n=len(g);V,f=chart_pins(g,chart);E=[e for e in combinations(V,2) if e not in f]
    z=implications(constraints(V,f),E,{});assert z is not None
    free=set(E)-z.keys();assert len(free)<=1 and all(a>=n for a,b in free)
    known={**f,**z}
    # Different old footprints make each new role distinguishable, even
    # if the unnamed vertices of a proposed extension can move.
    assert len({tuple(known[i,j] for i in range(n)) for j in V[n:]})==len(V[n:])
    for val in ((False,True) if free else (False,)):
        m={**known,**dict.fromkeys(free,val)}
        for k,c in ((4,True),(5,False)):
            assert all(any(m[e]!=c for e in combinations(Q,2)) for Q in combinations(V,k))
    return free


def check(generate=False):
    _,_,g=forward_stages(3,4,2);A=set(range(8));edge=(0,1)
    for name,S in [('seed',set(range(5))),('reflected',{0,1,2,4,6})]:
        for t in ((3,5),(4,4)):
            h,entry,first=prepared(g,S,edge,t);chart=seed_chart(h,A,S,edge[1],entry,first)
            cs=escape_formula(h,chart)
            path=Path(__file__).with_name('finish_edge_proofs')/f'{t[0]}{t[1]}-{name}-roles.rup'
            if generate:
                from pysat.solvers import Solver
                with Solver(name='glucose4',with_proof=True,bootstrap_with=cs) as sl:
                    assert not sl.solve();lines=sl.get_proof()
                path.write_text('\n'.join(lines)+'\n')
            steps=verify(cs,path.read_text().splitlines());free=pinned_completions(h,chart)
            print(t,name,'role certificate steps',steps,'undecided links',free)


if __name__=='__main__':
    import sys
    check('--generate' in sys.argv)
