"""Does a known 42 contain any [4,5] subsystem on 24? Check both color orders."""
from search_r55_catalogue_extension import DATA,read6
from check_diagonal_double_twice import bad_cliques
from pysat.card import CardEnc
from pysat.solvers import Solver

def test(lo,hi):
    V=list(range(1,43));size=CardEnc.atleast(V,24).clauses;lines=DATA.read_text().splitlines()
    for i in range(lo,hi):
        g=read6(lines[i]);cases=[[],[]]
        for q in bad_cliques(g,4):cases[int(q[1] in g[q[0]])].append([-v-1 for v in q])
        for color,C in enumerate(cases):
            with Solver(name='cadical195',bootstrap_with=C+size) as s:
                if s.solve():print('FOUND',i,color,[v-1 for v in V if v in s.get_model()],flush=True);return
    print('No 24 in either color order; catalogue index range',lo,hi,flush=True)

if __name__=='__main__':
    import sys
    test(*map(int,sys.argv[1:]))
