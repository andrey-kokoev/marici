"""One-point extension of Paley(101). No symmetry imposed on new pairs."""
from itertools import combinations
from pysat.solvers import Cadical195
p=101;Q={i*i%p for i in range(1,p)};C=[i for i in Q if (i-1)%p in Q];roots=[(0,1,*s) for s in combinations(C,3) if all((i-j)%p in Q for i,j in combinations(s,2))]
# Every square-class pair is an affine image of 0,1. Generate five-sets via their least pair instead.
def fives(xs,t=()):
 if len(t)==5:yield t;return
 for k,x in enumerate(xs):
    if len(xs)-k<5-len(t):return
    yield from fives([y for y in xs[k+1:] if (y-x)%p in Q],t+(x,))
F=list(fives(list(range(p))));assert 10*len(F)==(p*(p-1)//4)*len(roots)
clauses=[[-(i+1) for i in t] for t in F]+[[1+(2*i)%p for i in t] for t in F];print('clauses',len(clauses),flush=True)
if __name__=='__main__':
 import sys
 s=Cadical195(bootstrap_with=clauses);s.conf_budget(int(sys.argv[1]) if len(sys.argv)>1 else 10000);res=s.solve_limited();print('extension',res,'stats',s.accum_stats(),flush=True)
 if res:
    X={x for x in s.get_model() if x>0};assert all(any((abs(l) in X)==(l>0) for l in c) for c in clauses);print('A-neighbors',sorted(x-1 for x in X))
