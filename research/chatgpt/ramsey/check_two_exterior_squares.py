"""Conditional exterior-row audit on both routes. No chart or final matrix
supplies a pin. On the diagonal route classify all free exterior contacts.
On the triangle route verify the local consequence of a missed interior.
"""
from itertools import combinations,product
from test_seed_finish import before_preparation,forward_stages
from check_companion_side_growth import constraints,reduce_units
from check_boundary_orientation import legal
from check_preparation_rigidity import certified_unsat,lex_rows


def exterior(g,p,first):
    old=set(range(p+1));H=old-{p}-g[p] if first else old&g[p]
    Q,=[set(t) for t in combinations(sorted(H),4) if all(len(g[i]&set(t))==(2 if first else 1) for i in t)]
    return H,Q


def diagonal(g,p,H,Q,seed,edge,frame):
    from pysat.solvers import Solver
    y=p+1;n=y+1
    # Base includes the selected non-exterior trace, but no primary-to-H link.
    f={e:e[1] in g[e[0]] for e in combinations(range(n),2) if not(e[1]==y and e[0] in H)}
    local=constraints(range(n),f);z,_=reduce_units(local,{})
    tail,head=edge;mid,=g[tail]&seed&frame.corners;far,=(seed&frame.corners)-{tail,mid};u,=g[far]&frame.spokes
    # Name roles by their old contacts rather than a branch fixture index.
    A=frame.corners|frame.spokes;outside=set(range(p))-A
    P,=[i for i in outside if g[i]&frame.corners==frame.corners-{tail}]
    def findQ(v):
        row,=[i for i in outside if g[i]&frame.spokes==frame.spokes-{v}];return row
    headrow=findQ(head);other=findQ(u);free={P,headrow,other}
    assert all(z[i,y] is False for i in H-free) and all((i,y) not in z for i in free)
    assert Q&free=={P,headrow}
    f.update(z);V=range(24);ids={e:j+1 for j,e in enumerate(e for e in combinations(V,2) if e not in f)}
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,f)]
    lex_rows(cs,ids,n,24,len(ids));a,b=ids[P,y],ids[other,y]
    # Negate equality with a single XOR, leaving the head role unconstrained.
    steps=certified_unsat(cs+[[a,b],[-a,-b]])
    # Equality and the head flag are otherwise independent policy bits.
    with Solver(name='cadical195',bootstrap_with=cs) as sl:
        for common,headbit in product((False,True),repeat=2):
            pins=[(1 if val else -1)*ids[i,y] for i,val in [(P,common),(other,common),(headrow,headbit)]]
            assert sl.solve(assumptions=pins);model=set(sl.get_model());legal({**f,**{e:j in model for e,j in ids.items()}},24)
    # With the square contacts fixed the final outside bit is not forced
    # at 23. Ask only for a witness, then verify every clique directly.
    U=range(23);wrong={e:b for e,b in f.items() if e[1]<23}
    wrong.update({(P,y):False,(headrow,y):False,(other,y):True})
    un={e:j+1 for j,e in enumerate(e for e in combinations(U,2) if e not in wrong)}
    clauses=[[(1 if b else -1)*un[e] for e,b in cl] for cl,_ in constraints(U,wrong)]
    with Solver(name='cadical195',bootstrap_with=clauses) as sl:
        assert sl.solve();model=set(sl.get_model());legal({**wrong,**{e:j in model for e,j in un.items()}},23)
    print('Diagonal square',sorted(Q),'equal first bits',P,other,'free head bit',headrow,'RUP additions',steps)


def triangle(g,p,H,Q,seed,edge,frame):
    y=p+1;tail,head=edge;mid,=g[tail]&seed&frame.corners;far,=(seed&frame.corners)-{tail,mid}
    assert head in g[tail] and {far,y}<=g[p] and y not in g[far]
    W=g[far]&g[p]&set(range(y));assert len(W)==4 and W<=g[y]
    for i in H-Q:
        assert not g[i]&{tail,head,far}
    assert all(not g[s]&{far,y} for s in edge)
    # A p-neighbor misses far and y (both p-edges already full). It also
    # misses at least one seed end, else a first four. If y and that new
    # neighbor both miss i, then {y,far,i,missed end,new} is a second five.
    print('Triangle square',sorted(Q),'conditional compulsory hits',sorted(H-Q))


def check():
    _,_,g=forward_stages(3,4,2);edge=(0,1)
    for seed in (set(range(5)),{0,1,2,4,6}):
        for source in ((3,5),(4,4)):
            h,p,first,f=before_preparation(g,seed,edge,source);H,Q=exterior(h,p,first)
            (triangle if first else diagonal)(h,p,H,Q,seed,edge,f)

if __name__=='__main__':check()
