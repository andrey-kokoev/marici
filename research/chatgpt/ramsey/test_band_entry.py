from itertools import combinations
from ramsey_forward_constructor import forward_stages
from check_square_incidence_lift import select_band,footprints,lift
from check_flag_square_entry import entry_row
from check_band_entry import select_contacts


def test_band_entry():
    _,five,g=forward_stages(3,4,2);A=set(range(len(g)))
    for S in (set(range(len(five))),{0,1,2,4,6}):
        f=select_band(g,(0,1),S); mid,=g[0]&S&f.corners
        far,=S&f.corners-{0,mid}; u,=g[mid]&f.spokes; t,=f.corners-S
        for target,first in [((3,5),True),((4,4),False)]:
            keys=[('pole',)]+[('corner',c) for c in sorted(f.corners)]
            if not first:keys.extend(('spoke',v) for v in sorted(f.spokes))
            rows=dict(zip(keys,footprints(f,target),strict=True))
            old,w=select_contacts(g,S,rows,first)
            if first:
                assert old==S|{t} and w=={('corner',far):{(u,mid,far)}}
            else:
                assert old==A and w=={('corner',mid):{(u,1,mid)},('pole',):{(t,1,far),(t,next(iter(g[far]&f.spokes)),0)}}
            # Only now construct the source. Compare with the independent
            # obligations and check which selected roles can be dropped.
            src,_=lift(g,f,target);V=set(range(len(src)));ids=dict(zip(keys,sorted(V-A)))
            hits=old|{ids[k] for k in w};ref,(_,_,squares)=entry_row(src,S,A,target)
            assert (hits if first else V-hits)==ref and {ids[k]:v for k,v in w.items()}==squares
            obligations=[set(q) for q in combinations(V,4 if first else 3) if all((b in src[a])!=first for a,b in combinations(q,2))]
            assert all(hits&q for q in obligations)
            necessary={k for k in w if any(hits&q=={ids[k]} for q in obligations)}
            assert necessary==({('corner',far)} if first else {('pole',)})

if __name__=='__main__':
    test_band_entry(); print('First contacts, transported square witnesses and deletion checks passed on both frames.')
