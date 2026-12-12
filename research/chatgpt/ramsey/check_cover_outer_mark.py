"""Test which companion sites are needed to exclude each marked contact of the outer site."""
from itertools import combinations
from check_cover_mark_locality import graph,state,up,updated,third_y_row
from check_parent_miss_capacity import solve_n


def run(mark):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};s=up(up(state(seed,mark,None)));g=graph(s)
    for i,row in enumerate(updated(s,third_y_row),17):
        for v in row:g[v].add(i)
        g[i]=set(row)
    c,=(v for v in range(8,17) if {5,6,7}<=g[v]);out=[]
    for k in (1,2,3):
        sol,var,new=solve_n(g,k);pins=[-var[c,v] for v in new]+[-var[19,20]]+[var[19,v] for v in new[1:]]
        with sol:
            assert sol.solve(assumptions=pins);out.append([sol.solve(assumptions=pins+[var[e,20]]) for e in mark])
    print(mark,out)

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):run((i,j))
