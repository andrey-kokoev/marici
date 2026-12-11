"""Same old-contact writer for the two unit increases from the marked eight."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair, two_arm_step, shared_square
from ramsey_batch_links import wire_footprints
from check_flag_square_entry import extend_source


def minimal(family):
    return {s for s in family if not any(t < s for t in family)}


def grow(g,C,U,target):
    k,l=target; V=set(range(len(g)))
    arms=[frozenset((c,U[(i+2)%4],U[(i-1)%4])) for i,c in enumerate(C)]
    def cliques(size,sign):
        return [set(q) for q in combinations(V,size) if all((j in g[i])==sign for i,j in combinations(q,2))]
    hit=cliques(l-1,False); avoid=cliques(k-1,True)
    rows=[]
    for i,a in enumerate(arms):
        # Preserve the missing same-index spoke and expand the remaining
        # hitting clauses by union, absorbing nonminimal monomials.
        family={a}
        for q in hit:
            if not q&a:
                family=minimal({r|{v} for r in family for v in q-{U[i]}})
        rows.extend(sorted((r for r in family if not any(b<=r for b in avoid)
                            and sum(t<=r for t in arms)==1),key=lambda r:tuple(sorted(r))))
    # Least legal rotation-invariant row supported on the spoke orbit.
    poles=minimal({r for r in (frozenset(),frozenset(U)) if all(r&q for q in hit) and not any(b<=r for b in avoid)})
    pole,=poles
    return wire_footprints(g,rows+[pole],target)[0]


if __name__=='__main__':
    p,_=two_arm_step(initial_pair())
    for x,r in enumerate(p):
        for y in r:
            g,C,U=shared_square(p,(x,y))
            for via,n in [((3,5),13),((4,4),17)]:
                h=grow(g,C,U,via); assert len(h)==n
                _,m,_=extend_source(h,set(range(len(p))),set(range(len(g))),via)
                assert len(m)==276
                for k,b in [(4,True),(5,False)]:
                    assert not any(all(m[e]==b for e in combinations(q,2)) for q in combinations(range(24),k))
    print('Ten marks, both routes: checked 24 on every run.')
