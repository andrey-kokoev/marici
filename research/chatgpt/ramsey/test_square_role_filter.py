from itertools import combinations
from check_square_role_filter import square_roles
from check_square_incidence_lift import select_band,lift
from ramsey_batch_links import wire_footprints
from ramsey_forward_constructor import forward_stages


def test_roles():
    _,_,g=forward_stages(3,4,2)
    for seed in [set(range(5)),{0,1,2,4,6}]:
        f=select_band(g,(0,1),seed)
        for target in [(3,5),(4,4)]:
            rows,bad=square_roles(g,f,(3,4),target)
            expected={('copy',u) for u in f.spokes} if target==(3,5) else set()
            assert set(bad)==expected
            for _,u in bad:
                a,b=sorted(c for c in f.corners if u not in f.band[c]);assert (a,b) in bad['copy',u] and b in g[a]
            # Verify only after selecting the entire batch.
            h,tr=wire_footprints(g,list(rows.values()),target)
            assert h==lift(g,f,target)[0] and len(tr.forced)==len(list(combinations(rows,2)))

if __name__=='__main__':
    test_roles(); print('Role filter and forced batch links passed on both marked frames.')
