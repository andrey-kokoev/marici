"""One-site certificate for the 12--21 contact, without the two closing clauses."""
from itertools import combinations
from pysat.solvers import Solver
from check_separator_support_edges import audit


def conflict(cs,facts):
    # Record which old-clique clause forces each new literal.
    d={v:None for v in facts}
    while True:
        size=len(d)
        for c in cs:
            if any(l in d for l in c):continue
            r=[l for l in c if -l not in d]
            if not r:
                used=[];seen=set()
                def visit(edge,cl):
                    for l in cl:
                        if l!=edge and -l not in seen and d[-l] is not None:
                            seen.add(-l);visit(-l,d[-l])
                    used.append((edge,cl))
                visit(None,c);return used
            if len(r)==1:d[r[0]]=c
        if len(d)==size:return None


def probe(s,h,support,sep,flip,b,var,triangle,mark,cs):
    w,=(v for v in support if set(mark)<=h[v]);first,=(v for v in support if len(h[v]&{5,6,7})==1)
    z,=(v for v in support if 5 in h[v] and 6 not in h[v]);last,=(v for v in support if 6 in h[v] and mark[0] not in h[v]);rev={l:e for e,l in var.items()}
    drop={frozenset((-1 if col else 1)*var[e] for e in combinations(sorted(q),2) if e in var) for q,col in [({w,20,5,first,22},False),({w,flip,7,20},True)]};base=[c for c in cs if frozenset(c) not in drop and all(22 not in rev[abs(l)] for l in c)]
    facts=[-var[z,18],var[last,17],var[sep,21],-var[6,21],-var[first,21]]
    with Solver(bootstrap_with=base) as sol:
        # Removing any one of these five pins admits a model on the reduced frame.
        assert all(sol.solve(assumptions=facts[:i]+facts[i+1:]) for i in range(len(facts)))
    proofs=[conflict(base,facts+[color*var[z,21]]) for color in (1,-1)]
    assert all(proofs);print(mark,'separator',sep,'split site',z,'deduction counts',list(map(len,proofs)))

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):audit((i,j),True,probe)
