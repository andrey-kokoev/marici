"""Run the inherited-mark pipeline first; check the other chart only afterwards."""
from itertools import combinations
from check_seed_finish import finish
from check_square_incidence_lift import select_band
from check_square_role_filter import square_roles
from check_band_entry import select_contacts
from check_seed_boundary_batch import boundary_batch
from check_seed_path_preparation import path_preparation
from check_pivot_reservation_write import select
from ramsey_batch_links import wire_footprints
from ramsey_forward_constructor import forward_stages


def before_preparation(g,seed,edge,source):
    A=set(range(len(g)));frame=select_band(g,edge,seed)
    roles,_=square_roles(g,frame,(3,4),source)
    src,_=wire_footprints(g,list(roles.values()),source)
    entry=len(src);ids=dict(zip(roles,range(len(A),entry),strict=True))
    growing_first=source[0]<4
    old,outer=select_contacts(g,seed,roles,growing_first);hits=old|{ids[k] for k in outer}
    h,_=wire_footprints(src,[hits if growing_first else set(range(entry))-hits],(4,5))
    h,*_=boundary_batch(h,entry,seed,edge,frame,ids,growing_first)
    return h,entry,growing_first,frame


def prepared(g,seed,edge,source):
    h,entry,growing_first,frame=before_preparation(g,seed,edge,source)
    h,*_=path_preparation(h,entry,frame,seed,edge,growing_first)
    return h,entry,growing_first


def run(g,seed,edge,source):
    h,entry,growing_first=prepared(g,seed,edge,source)
    chart,matrix,free=finish(h,set(range(len(g))),seed,edge[1],entry,growing_first)
    return h,chart,matrix,free


def test_finish():
    _,_,square=forward_stages(3,4,2)
    for perm in (tuple(range(8)),(5,7,0,4,1,6,3,2)):
        g=[set() for _ in perm]
        for i,r in enumerate(square):g[perm[i]]={perm[j] for j in r}
        for s in (set(range(5)),{0,1,2,4,6}):
            for source in ((3,5),(4,4)):
                h,c,m,free=run(g,{perm[i] for i in s},(perm[0],perm[1]),source)
                assert c==select(h)
                assert set(m)==set(combinations(range(24),2))
                assert all(m[i,j]==(j in h[i]) for i,j in combinations(range(len(h)),2))
                for k,color in [(4,True),(5,False)]:
                    assert all(any(m[e]!=color for e in combinations(t,2)) for t in combinations(range(24),k))
                assert all(i>=len(h) for i,j in free)

if __name__=='__main__':
    test_finish();print('Seed-selected final charts and legal order-24 writes passed on both routes, both orientations and a relabeling.')
