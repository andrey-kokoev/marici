"""Abstract 7 -> 8 candidate. A fresh token is an output name only."""
from itertools import permutations
from check_centre_tag_inverse import read_eight
from ramsey_forward_constructor import forward_stages


def extend(g,mark,o,x):
    assert x not in g
    latest,=g[o]
    a,_=mark
    assert a in g[latest]
    b,=g[latest]-{o,a}
    centre,=(g[a]&g[b])-{latest}
    contacts={o,centre}
    return {**{v:(r|{x} if v in contacts else set(r)) for v,r in g.items()},x:contacts}


def audit():
    rows=list(forward_stages(3,4,2))[-1]
    for p in permutations(range(8)):
        def stage(n):return {p[i]:{p[j] for j in rows[i] if j<n} for i in range(n)}
        o,=[v for v,r in stage(6).items() if not r]; old=stage(7);mark=p[0],p[1]
        new=extend(old,mark,o,p[7]);assert new==stage(8)
        x,ends,centre=read_eight(new,mark,o)
        assert (ends,centre)==((p[0],p[2]),p[3])
        assert {v:r-{x} for v,r in new.items() if v!=x}==old
    print('40320 relabelings: predicted all signed links and recovered exact predecessor')

if __name__=='__main__':audit()
