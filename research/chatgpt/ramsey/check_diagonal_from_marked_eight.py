"""Exact completion audit, not a search-free writer. No Paley graph input."""
from itertools import combinations
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from check_local_square_double_return_36 import forward


def run():
    g,_=forward({i:{(i-1)%5,(i+1)%5} for i in range(5)},(0,1),None)
    pool=IDPool(); V=range(17); old=range(8); new=range(8,17)
    def e(i,j):return pool.id(tuple(sorted((i,j))))
    with Solver(name='cadical195') as s:
        for i,j in combinations(old,2):s.add_clause([e(i,j) if j in g[i] else -e(i,j)])
        for q in combinations(V,4):
            row=[e(i,j) for i,j in combinations(q,2)]
            s.add_clause(row);s.add_clause([-a for a in row])
        # R(3,4)=9 bounds each colour neighbourhood by eight, hence equality.
        for i in V:s.append_formula(CardEnc.equals([e(i,j) for j in V if j!=i],8,vpool=pool,encoding=EncType.seqcounter).clauses)
        # Sort fresh vertices by their eight old contacts; equal rows allowed.
        for u,v in zip(new,range(9,17)):
            diff=[]
            for i in old:
                a,b=e(i,u),e(i,v);s.add_clause(diff+[-a,b]);d=pool.id(('diff',i,u));s.add_clause([-d,a,b]);s.add_clause([-d,-a,-b]);diff.append(d)
        answers=[]
        while s.solve():
            model=set(s.get_model());rows=tuple(tuple(i for i in old if e(i,u) in model) for u in new)
            inside=tuple((i,j) for i,j in combinations(new,2) if e(i,j) in model)
            answers.append((rows,inside));s.add_clause([(-e(i,j) if e(i,j) in model else e(i,j)) for i,j in combinations(V,2) if j>=8])
        assert answers and all(len(set(r))==9 for r,_ in answers)
        print('completions:',len(answers),'distinct contact designs:',len({r for r,_ in answers}))
        assert len(answers)==2
        (r,A),(q,B)=answers
        assert len({tuple(i for i in row if i<4) for row in r})==9
        assert all(set(x)&set(range(4))==set(y)&set(range(4)) for x,y in zip(r,q))
        flip={4:6,6:4,5:7,7:5}
        assert A==B and all({flip.get(i,i) for i in x}==set(y) for x,y in zip(r,q))
        assert all({flip.get(i,i) for i in g[j]}==g[flip.get(j,j)] for j in old)
        print('same complete old-contact rows:',sum(x==y for x,y in zip(r,q)),
              '; changed internal pairs under four-role alignment:',len(set(A)^set(B)))

if __name__=='__main__':run()
