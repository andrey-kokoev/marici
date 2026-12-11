"""Project the cost-six spoke budget from retained columns by propagation.
No complete-row feasibility queries and no pinned values for unnamed edges.
A literal test here means propagation only (Solver.propagate, not solve)."""
from itertools import combinations
from pysat.solvers import Solver
from check_spoke_role_writer import F,V,v,x,old,row

def audit():
    with Solver(name='g3',bootstrap_with=old+row) as s:
        ok=lambda a:s.propagate(assumptions=a)[0]
        live=[]
        for k in range(7):
            for d in combinations(sorted(F),k):
                D=set(d);a=[x[i]*(-1 if i in D else 1) for i in sorted(F)]
                if ok(a):live.append((d,a))
        print('survive propagation',len(live),[d for d,a in live],flush=True);fails={};units={};still=[]
        for d,a in live:
            split=[e for e,i in v.items() if not ok(a+[i]) and not ok(a+[-i])];
            if split:fails[d]=split;continue
            still.append(d);p={i for i in V if not ok(a+[-x[i]])};units[d]=p
        core=set.intersection(*units.values());print('after one split',len(still),still,'forced',sorted(core));print('split intersections',set.intersection(*(set(es) for es in fails.values())) if fails else '-')
        return live,fails,units
if __name__=='__main__':audit()
