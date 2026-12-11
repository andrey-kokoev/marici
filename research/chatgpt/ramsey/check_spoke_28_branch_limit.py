"""Independent five-subset encoding of unrestricted append-only growth.
Pin only the chosen prefix. Check each SAT witness directly. No symmetry
breaking, row budgets, catalogue data, branch roles, or mutual-bit pins."""
from itertools import combinations
from pysat.solvers import Solver
from check_55_recursive_common_misses import run

def extend(g,n):
    k=len(g);v={e:i for i,e in enumerate((e for e in combinations(range(n),2) if e[1]>=k),1)}
    with Solver(name='glucose4') as s:
        for q in combinations(range(n),5):
            es=list(combinations(q,2));old={j in g[i] for i,j in es if j<k}
            for b in (False,True):
                if not old-{b}:s.add_clause([v[e]*(-1 if b else 1) for e in es if e in v])
        if not s.solve():return None
        m=set(s.get_model());h=[r.copy() for r in g]
        for j in range(k,n):
            r={i for i in range(j) if v[i,j] in m};h.append(r)
            for i in r:h[i].add(j)
        assert all(len({j in h[i] for i,j in combinations(q,2)})==2 for q in combinations(range(n),5));return h
if __name__=='__main__':
    g=run((3,5),False)
    for k,n,want in [(28,32,True),(28,33,False),(27,33,True)]:
        h=extend([r&set(range(k)) for r in g[:k]],n);print(k,'to',n,h is not None,flush=True);assert (h is not None)==want
        if h is not None:print('new row contacts', [sorted(h[j]&set(range(j))) for j in range(k,n)],flush=True)
