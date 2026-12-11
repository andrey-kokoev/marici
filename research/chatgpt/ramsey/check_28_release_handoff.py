"""Experimental adapter on the existing order-28 return value. No route
label or list of pairs as input. The next writer receives a budget, guard
clauses and fixed companion contacts; it makes no companion search."""
from dataclasses import dataclass
from itertools import combinations
from check_release_shadow_triangles import rowsolver,run

@dataclass(frozen=True)
class Release:
    footprint:frozenset
    cost:int
    companion_cost:int
    obligations:tuple
    companion:frozenset
    mutual_first:bool=False

    def accepts_minimum_row(self,r):
        # Caller supplies a legal standalone row on this parent.
        return len(self.footprint-r)==self.cost and all(r.intersection(q) for q in self.obligations)

def make_release(g):
    n=len(g);assert n==28
    batch=tuple(range(n-4,n));F=frozenset.intersection(*(frozenset(g[i]) for i in batch));V=set(range(n));tri=[q for q in combinations(range(n),3) if all(j not in g[i] for i,j in combinations(q,2))];assert all(j not in g[i] for i,j in combinations(batch,2))
    for d in range(len(F)+1):
        solver,v=rowsolver(g,F,d)
        with solver:
            if solver.solve():break
    # Both measured routes have minimum X missing the last three seats.
    s,x=rowsolver(g,F,d)
    with s:
        tail=batch[1:];assert all(not s.solve(assumptions=[x[i]]) for i in tail)
        for k in range(len(F)+1):
            yy,y=rowsolver(g,F,k)
            with yy:
                yy.add_clause([y[i] for i in tail]);
                if not yy.solve():continue
                M={i for i in V if not yy.solve(assumptions=[y[i]])};break
        miss={i for i in V if not s.solve(assumptions=[x[i]])};qs=set()
        for t in tri:
            if set(t)<=M and s.solve(assumptions=[-x[i] for i in t]):qs.add(frozenset(t)-miss)
        guard=tuple(sorted(tuple(sorted(q)) for q in qs if not any(p<q for p in qs)))
        for q in guard:s.add_clause([x[i] for i in q]);
        assert s.solve()
        yy,y=rowsolver(g,F,k)
        with yy:
            yy.add_clause([y[i] for i in tail]);
            for t in tri:
                if s.solve(assumptions=[-x[i] for i in t]):yy.add_clause([y[i] for i in t])
            assert yy.solve(),'no single companion for all rows accepted by this guard';model=set(yy.get_model());Y=frozenset(i for i in V if y[i] in model)
    return Release(F,d,k,guard,Y)

if __name__=='__main__':
    for via in [(4,4),(3,5)]:
        g=run(via,False);r=make_release(g);s,x=rowsolver(g,r.footprint,r.cost);passed=total=0
        with s:
            while s.solve():
                m=set(s.get_model());X={i for i in x if x[i] in m};s.add_clause([x[i]*(-1 if i in X else 1) for i in x]);total+=1
                if r.accepts_minimum_row(X):
                    passed+=1;assert not any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(set(x)-X-r.companion,3))
        print(via,r.cost,r.companion_cost,r.obligations,passed,total,sorted(r.companion))
