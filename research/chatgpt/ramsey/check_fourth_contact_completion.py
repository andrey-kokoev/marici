"""Transfer the older parent-only completion probe to the actual frontier diagonal tour."""
from itertools import combinations
from check_frontier_diagonal_full_tour import graph,state,up
from check_parent_miss_capacity import solve_n


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};s=state(seed,(0,1),None)
    child=graph(up(up(up(s))));base=[child[i]&set(range(20)) for i in range(20)]
    row=child[20]&set(range(20));print('recorded contact 8--20:',8 in row)
    for k in range(1,5):
        solver,var,new=solve_n(base,k)
        with solver:
            for flip in [False,True]:
                fixed=row^{8} if flip else row
                ok=solver.solve(assumptions=[var[i,20]*(1 if i in fixed else -1) for i in range(20)])
                if ok:
                    model=set(solver.get_model());V=range(20+k)
                    def edge(i,j):return (j in base[i]) if j<20 else var[i,j] in model
                    for size,b in [(4,True),(5,False)]:assert not any(all(edge(i,j)==b for i,j in combinations(q,2)) for q in combinations(V,size))
                print(20+k,'flip' if flip else 'recorded',ok)
                if not flip:assert ok
            if k==4:
                pinned=set(range(8))|{17,18,19};ext=sorted(set(range(20))-pinned)
                assumptions=[var[i,20]*(1 if i in row else -1) for i in pinned];masks=[]
                while solver.solve(assumptions=assumptions):
                    m=set(solver.get_model());hits={i for i in ext if var[i,20] in m};masks.append(sorted(hits))
                    solver.add_clause([var[i,20]*(-1 if i in hits else 1) for i in ext])
                print('exterior Y contacts at 24, fixing only band and entrant contacts:',masks)
                assert sorted(row&set(ext)) in masks

if __name__=='__main__':run()
