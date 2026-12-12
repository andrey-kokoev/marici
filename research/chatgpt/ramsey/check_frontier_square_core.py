"""Find short contradictions and print the fixed clique witness for each clause."""
from itertools import combinations
from check_frontier_square_glue import run
from pysat.solvers import Solver


def inspect(a,ids,w):
    inv={v:k for k,v in ids.items()}; print('placement',a)
    # Seek a negative clause all of whose edges are forced Y by unit clauses.
    for c in sorted(w,key=len):
        if all((-v,) in w for v in c):
            for d in [(-v,) for v in c]+[c]:print([inv[abs(v)] for v in d], w[d])
            return
    clauses=list(sorted(w,key=len)); n=max(inv)+1
    with Solver(name='g4',bootstrap_with=[[-n-i,*c] for i,c in enumerate(clauses)]) as s:
        assert not s.solve(assumptions=list(range(n,n+len(clauses))))
        core=s.get_core()
        for v in list(core):
            test=[i for i in core if i!=v]
            if not s.solve(assumptions=test):core=test
        for i in core:
            d=clauses[i-n];print([inv[abs(v)] for v in d],w[d])

if __name__=='__main__':run(22,inspect)
