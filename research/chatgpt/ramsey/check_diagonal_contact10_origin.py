"""Trace 10--17, its copy 10--19, and the common seats lost by the flip.
SAT tests use only the parent matrix; no chart pins or recorded finish."""
from itertools import combinations as K,combinations_with_replacement as KR
from check_finish_seat_necessity import parent
from check_parent_miss_capacity import solve_n
from check_flag_square_entry import entry_row
from check_pivot_reservation_write import write_batch
from check_marked_round_trip import shared_square,two_arm_step,initial_pair,complementing_turn
p,_=two_arm_step(initial_pair());s,C,U=shared_square(p,(0,1));src,_=complementing_turn(s,C,U);T=set(range(5,8));r,(layers,needs,sq)=entry_row(src,set(range(5)),set(range(8)),(4,4));print('10 second to added stage',sorted(T-src[10]),'square keys',sorted(sq),'row contains 10',10 in r)
g=parent((4,4));_,m,_=write_batch(g);bad=[q for q in K(range(24),5) if {10,19}<=set(q) and all(not m[e] for e in K(q,2) if e!=(10,19))];print('recorded second fives after flip',bad)
for flip in (False,True):
    h=[q.copy() for q in g];
    if flip:h[10].remove(19);h[19].remove(10)
    for k in range(1,5):
        s,var,new=solve_n(h,k);profiles=[]
        with s:
            for t in range(k+1):
                # All new vertices meet compulsory pivot 18; only count its common seats.
                assert not s.solve(assumptions=[-var[18,new[0]]]);a=[var[19,x]*(1 if i<t else -1) for i,x in enumerate(new)]
                if s.solve(assumptions=a):
                    profiles.append(t)
                    if t==k-1:
                        from itertools import product
                        x=new[-1];trip=(10,13,15);masks=[bits for bits in product((0,1),repeat=3) if s.solve(assumptions=a+[var[i,x]*(2*b-1) for i,b in zip(trip,bits)])];print('  noncommon row first on (10,13,15), common seats',t, [''.join(map(str,b)) for b in masks])
        print('flip',flip,'new',k,'possible common counts',profiles)
