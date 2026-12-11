"""Classify extensions on named sites for every growing proper hinge subset.
Requires python-sat and sympy. Search is in the audit, not the growth rule.
"""
from collections import Counter
from itertools import combinations
from check_axis_hinges_free_cut import geometry,partition,events,evalat,F
from check_slant_hinges_free_cut import observations,k,exceptions,specialization,X


def refute(rows):
    """Independent UNSAT check: simplify units, then refute both signs."""
    while rows:
        c=min(rows,key=len)
        if not c:return True
        def assign(i):return [tuple(j for j in r if j!=-i) for r in rows if i not in r]
        i=c[0]
        if len(c)>1:return refute(assign(i)) and refute(assign(-i))
        rows=assign(i)
    return False


def classify(xs,t):
    from pysat.solvers import Solver
    edges=list(combinations(range(len(xs)),2)); ids={e:i for i,e in enumerate(edges,1)}
    clauses=[]
    for e,v in t.items():
        if v&1:clauses.append([ids[e]])
        if v&2:clauses.append([-ids[e]])
    for four in combinations(range(len(xs)),4):
        row=[ids[e] for e in combinations(four,2)]
        clauses.extend([row,[-i for i in row]])
    with Solver(name='g4',bootstrap_with=clauses) as s:
        for count in range(2):
            if not s.solve():
                assert refute(clauses)
                return count
            model=set(s.get_model()); row=[i if i in model else -i for i in ids.values()]
            assert all(any(i in model for i in c) for c in clauses)
            block=[-i for i in row];clauses.append(block);s.add_clause(block)
        return 2


def cases(hs):
    if 1 in hs:
        yield 'generic',observations(k,hs)
        for f in sorted(exceptions(hs),key=str):
            v=specialization(f)
            if v is not None and f.as_expr()!=X-1:yield str(f.as_expr()),observations(v,hs)
    else:
        kw=dict(geometry=geometry,hinges=hs);data=partition(events(**kw)|{F(0)})
        for (lo,x),(hi,y) in zip(data,data[1:]):
            yield f'{x}<e<{y}',evalat((lo[1]+hi[0])/2,**kw)
            if x not in (-1,0):yield str(x),evalat(x,**kw)


def audit():
    total=Counter()
    for m in (1,2,3):
        for hs in combinations(range(4),m):
            counts=Counter()
            for label,(xs,t) in cases(hs):
                n=classify(xs,t);counts[n]+=1
                if n<2:print('exception',hs,label,n,'conflict',3 in t.values(),flush=True)
            total.update(counts);print(hs,counts,flush=True)
    print('all cases:',total)

if __name__=='__main__':audit()
