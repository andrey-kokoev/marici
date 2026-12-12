"""Distinguish prefix recovery from batch serialization by permuting only the last four sites."""
from itertools import permutations
from check_frontier_diagonal_full_tour import state,State,up,graph,cut,pentagon
from check_frontier_fourth_path import pending
from check_pivot_reservation_write import select
from check_parent_miss_capacity import solve_n


def run():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            m=i,j;s=state(seed,m,None);e=up(s);p=up(e);h=up(p);V=set(range(20));g=[ns&V for ns in list(graph(h).values())[:20]];d=dict(enumerate(g))
            _,closes,_,_,_=pending(d,tuple(range(20)),m);(a,_,b),=closes(g[19]);chart=select(g);(cover,unique),_=chart.covers;assert unique
            counts=[0]*4
            for perm in permutations(range(20,24)):
                move=dict(zip(range(20,24),perm));f=lambda v:move.get(v,v)
                alt=State(h.sites,m,h.tag,frozenset(tuple(sorted((f(u),f(v)))) for u,v in h.yes));row=graph(alt)[20];parent=cut(alt,17)
                assert parent==p and cut(parent,8)==e and pentagon(e)==s
                if row&{17,18,19}=={17,18,19}:
                    counts[0]+=1;counts[1]+=int({a,b}<=row);counts[2]+=int(cover in row);assert (cover in row)==({a,b}<=row)
                counts[3]+=int(alt==h)
            solver,var,_=solve_n(g,4)
            with solver:
                pins=[var[v,20] for v in (17,18,19,cover)]
                assert solver.solve(assumptions=pins)
                avoid=any(solver.solve(assumptions=pins+[-var[v,20]]) for v in (a,b))
                rim={5,6,7};assert {v for v in range(8,17) if rim<=g[v]}=={cover}
                assert counts==[18,6,6,1] and not avoid
                # Is contact to the cover alone enough? Distinguish the first common seat
                # from the last seat, which need not meet both pivot-edge ends.
                row=graph(h)[20]&V
                def varies(pins):return any(solver.solve(assumptions=pins+[var[v,20]*(-1 if v in row else 1)]) for v in V)
                assert not varies([var[cover,20]])
                none=solver.solve(assumptions=[-var[cover,v] for v in range(20,24)])
                two=solver.solve(assumptions=[var[cover,v] for v in (20,21)])
                assert not none and not two
                print(m,'cover',cover,'permutation counts',counts,'can omit cover / meet twice',none,two)

if __name__=='__main__':run()
