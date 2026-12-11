"""Search-free site construction; SAT only tests partial color assignments."""
from itertools import combinations
from pysat.solvers import Solver
from check_meet_project_step import join, foot

V=((-1,0),(1,0),(1,1),(0,2),(-1,2))
axes=[join(V[i],V[(i+1)%5]) for i in range(1,5)]  # exclude the marked join

def image(p,l):return tuple(2*f-x for f,x in zip(foot(p,l),p))
def pair(a,b):return tuple(sorted((a,b)))

if __name__=='__main__':
    copies=[V]+[[image(p,l) for p in V] for l in axes]
    sites=sorted({p for copy in copies for p in copy}); assert len(sites)==17
    assert all(len(set(copy)-set(V))==3 for copy in copies[1:])
    var={e:i for i,e in enumerate(combinations(sites,2),1)}
    pins={var[pair(copy[i],copy[j])]*(1 if j-i in (1,4) else -1)
          for copy in copies for i,j in combinations(range(5),2)}
    assert not(pins & {-x for x in pins})
    clauses=[[x] for x in pins]
    for four in combinations(sites,4):
        r=[var[e] for e in combinations(four,2)]; clauses.extend([r,[-x for x in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve(); model=set(s.get_model())
        assert all(0<sum(var[e] in model for e in combinations(f,2))<6 for f in combinations(sites,4))
        unfixed=next((e for e,x in var.items() if s.solve(assumptions=[-x if x in model else x])),None)
        assert unfixed is not None
        print('sites:',len(sites),'transported pair colors:',len(pins),'ambiguous pair:',unfixed)
        for l in axes:
            for (a,b),x in var.items():
                y=var.get(pair(image(a,l),image(b,l)))
                if y is not None and x!=y:s.add_clause([-x,y]);s.add_clause([x,-y])
        assert not s.solve();print('transport on all live reflected pairs: UNSAT')
