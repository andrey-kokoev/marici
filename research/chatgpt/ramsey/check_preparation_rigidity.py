"""Conditional test *before* the path preparation. Not called by any selector.
Run with: uv run --offline --no-project --with python-sat python -B check_preparation_rigidity.py
Glucose produces RUP proofs on demand. MiniSat checks them by propagation only.
"""
from itertools import combinations
from test_seed_finish import before_preparation,forward_stages,path_preparation
from check_companion_side_growth import constraints


# One counterexample on the diagonal route. Each row lists first contacts to
# all older vertices, including earlier members of these five. No SAT solver
# or reference completion is needed to check this witness.
DIAGONAL=[(6,8,11,13,17,18),(0,2,5,7,10,12,16,17,18),
          (2,3,4,5,6,8,10,18,19,20),(1,2,7,8,9,15,17,18,19,20),
          (3,4,9,11,12,14,17,18,19)]


def diagonal(g,perm):
    h=[r.copy() for r in g];A=set(range(8));assert len(g)==19
    for row in DIAGONAL:
        v=len(h);R={perm.get(i,i) for i in row};assert all(i<v for i in R)
        h.append(R)
        for i in R:h[i].add(v)
        W=R&A;assert sorted(len(h[i]&W) for i in W)!=[1,1,2,2]
    for k,c in ((4,True),(5,False)):
        assert all(any((j in h[i])!=c for i,j in combinations(q,2)) for q in combinations(range(24),k))


def escape(g,rows):
    n=len(g);V=range(24);old={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in old)}
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,old)]
    # Some particular required row is absent, regardless of new vertex names.
    aux=len(ids);absent=[]
    for R in rows:
        aux+=1;absent.append(aux)
        for j in V[n:]:cs.append([-aux]+[(-1 if i in R else 1)*ids[i,j] for i in range(n)])
    cs.append(absent)
    lex_rows(cs,ids,n,V.stop,aux)
    return cs


def lex_rows(cs,ids,n,order,aux):
    # Any counterexample can be named in increasing lexicographic order of
    # old contacts. Equal rows need no tie-break. Prefix-equality auxiliaries
    # can be set to true exactly while the two row prefixes agree.
    for j in range(n,order-1):
        guard=[]
        for i in range(n):
            a,b=ids[i,j],ids[i,j+1];cs.append(guard+[-a,b]);aux+=1
            cs.extend((guard+[a,b,aux],guard+[-a,-b,aux]));guard=[-aux]


def certified_unsat(cs):
    from pysat.solvers import Solver
    with Solver(name='glucose4',bootstrap_with=cs,with_proof=True) as prover:
        assert prover.solve() is False
        proof=prover.get_proof()
    with Solver(name='minisat22',bootstrap_with=cs) as checker:
        checked=0
        for line in proof:
            if line.startswith('d '):continue
            *cl,end=map(int,line.split());assert end==0
            ok,_=checker.propagate(assumptions=[-lit for lit in cl]);assert not ok
            checked+=1
            if not cl:return checked
            checker.add_clause(cl)
    raise AssertionError('missing empty clause')


def reflection(g,batches,other):
    pm=dict(enumerate((0,1,2,6,4,7,3,5)));start=8
    for stop in batches:
        prev=set(range(start));target={pm[i] for i in prev}
        for j in range(start,stop):
            k,=[k for k in range(start,stop) if {pm[i] for i in g[j]&prev}==other[k]&target];pm[j]=k
        start=stop
    assert len(set(pm.values()))==len(g)==len(other) and all({pm[i] for i in R}==other[pm[j]] for j,R in enumerate(g))
    return pm


def check():
    _,_,g=forward_stages(3,4,2);edge=(0,1);S=set(range(5));T={0,1,2,4,6}
    for source in ((4,4),(3,5)):
        h,p,first,frame=before_preparation(g,S,edge,source)
        other,y,_,ff=before_preparation(g,T,edge,source)
        if not first:
            pm=reflection(h,(17,18,19),other);diagonal(h,{});diagonal(other,pm)
            print('Diagonal: legal 24 with no new path footprint in either orientation.');continue
        full,rows,*_=path_preparation(h,p,frame,S,edge,first)
        reflected,*_=path_preparation(other,y,ff,T,edge,first)
        reflection(full,(13,14,17,19),reflected)
        # The two required rows are distinct. The mutual miss then follows
        # from their common old first edge (otherwise a first four).
        R,B=rows.values();assert any(j in h[i] for i,j in combinations(R&B,2))
        print('Triangle: verified absent-row refutation;',certified_unsat(escape(h,rows.values())),'RUP clauses.')


if __name__=='__main__':check()
