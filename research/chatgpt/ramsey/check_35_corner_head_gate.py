"""SAT test of both corner/head choices. No preassigned pole, band or new row."""
from itertools import combinations, product
from pysat.solvers import Solver
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square


def audit():
    seed,_=two_arm_step(initial_pair());E={e:k for k,e in enumerate(combinations(range(13),2),1)}
    for a,r in enumerate(seed):
        for h in r:
            g,_,_=shared_square(seed,(a,h));corners={i for i,v in enumerate(g) if len(v)==3};early,=seed[a]&corners;late,=(g[a]&corners)-{early}
            with Solver(name='g3') as s:
                for (i,j),v in E.items():
                    if j<8:s.add_clause([v if j in g[i] else -v])
                for n,sign in ((3,-1),(5,1)):
                    for q in combinations(range(13),n):s.add_clause([sign*E[e] for e in combinations(q,2)])
                flags=[];aux=max(E.values())+1
                for c in (early,late):
                    terms=[]
                    for x in range(8,13):
                        u,v=E[c,x],E[h,x];t=aux;aux+=1;terms.append(t)
                        for clause in ([-t,u],[-t,v],[t,-u,-v]):s.add_clause(clause)
                    f=aux;aux+=1;flags.append(f);s.add_clause([-f]+terms)
                    for t in terms:s.add_clause([-t,f])
                for p in product((False,True),repeat=2):
                    assert s.solve(assumptions=[v if b else -v for v,b in zip(flags,p)])==(p[0]!=p[1])
    print('10 directed marks: precisely the two exclusive corner/head choices are satisfiable')

if __name__=='__main__':audit()
