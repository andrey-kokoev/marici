"""Free extension of the recorded eight: no order-13 host or reflection clauses."""
from itertools import combinations
from pysat.solvers import Solver
from ramsey_forward_constructor import forward_stages


def audit():
    g=list(forward_stages(3,4,2))[-1]
    for n,empty,nonempty in [(12,(),range(8,12)),(13,(),range(8,13)),(13,(8,9),()),(13,(12,),range(8,12)),(13,(8,),range(9,13))]:
        E={p:i for i,p in enumerate(combinations(range(n),2),1)};incident=lambda q:[E[e] for e in combinations(q,2)]
        with Solver(name='g3') as s:
            for (i,j),v in E.items():
                if j<8:s.add_clause([v if j in g[i] else -v])
            for q in combinations(range(n),3):s.add_clause([-v for v in incident(q)])
            for q in combinations(range(n),5):s.add_clause(incident(q))
            for j in empty:
                for i in range(8):s.add_clause([-E[i,j]])
            for j in nonempty:s.add_clause([E[i,j] for i in range(8)])
            print(n,'empty',tuple(empty),'nonempty',tuple(nonempty),'SAT',s.solve())

if __name__=='__main__':audit()
