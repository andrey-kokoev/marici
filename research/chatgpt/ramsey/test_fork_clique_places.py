"""Check the source clique budgets and the sharp partial-amalgam statement."""
from itertools import combinations
from ramsey_forward_constructor import forward_stages
from check_square_incidence_lift import select_band,lift
from check_fork_clique_places import remaining_places,fork_obstruction,keep_seed_path


def test_places_and_join():
    _,five,g=forward_stages(3,4,2); S=set(range(len(five)))
    frames=[(s,select_band(g,(0,1),s)) for s in (S,{0,1,2,4,6})]
    for seed,frame in frames:
        for _,d in frames:fork_obstruction(g,frame,d)
        tri,_=lift(g,frame,(3,5));diag,_=lift(g,frame,(4,4))
        for src,t,size in [(tri,(3,5),78),(diag,(4,4),68)]:
            _,places=remaining_places(src,t,(4,5));assert len(places)==size
        out,forced,chosen=keep_seed_path(g,frame,seed);assert len(out)==21 and (forced,chosen)==(18,6)
        # Check the two induced matrices, not just global legality. The
        # second is the entire triangle source except for its non-seed arm.
        assert all(r==out[i]&set(range(17)) for i,r in enumerate(diag))
        keep=sorted(frame.corners&seed)
        mapping={i:i for i in range(8)};mapping[8]=20
        mapping.update({9+sorted(frame.corners).index(c):17+j for j,c in enumerate(keep)})
        assert len(mapping)==12 and all((j in tri[i])==(mapping[j] in out[mapping[i]]) for i,j in combinations(mapping,2))
        assert all(any((j in out[i])!=c for i,j in combinations(q,2)) for k,c in [(4,True),(5,False)] for q in combinations(range(21),k))


if __name__=='__main__':
    test_places_and_join();print('Both budgets, all four orientation pairs, and both induced partial joins passed.')
