"""Distinguish 8--12 from 8--4 before any finish roles are reserved."""
from collections import Counter
from check_finish_seat_necessity import parent
from check_parent_miss_capacity import solve_n
from check_pivot_reservation_write import rare_marks,blue_pair_templates

g=parent((3,5));V=set(range(19))
for n in (16,17,18,19):
    W=set(range(n));h=[r&W for r in g[:n]];print(n,list(rare_marks(h)),blue_pair_templates(h).get((1,12)))
p,E,F=next(rare_marks(g));print('distinguished neighbor',F&g[p]);counts=Counter();s,links,_=solve_n(g,1)
with s:
    while s.solve(assumptions=[-links[p,19]]):
        z=s.get_model();s.add_clause([-x for x in z]);r={i for i in V if links[i,19] in z};assert E<=r and not F&r;counts[(4 in r,12 in r)]+=1
print('first at (4,12) among all rows missing 8',counts)
