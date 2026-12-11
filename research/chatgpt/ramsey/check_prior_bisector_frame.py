"""Retain or forget the ordered bisectors used for the seed centre."""
from itertools import permutations
from ramsey_forward_constructor import initial_pair, two_arm_step
from check_first_pga_pentagon_center import elem, norm, sub


def audit():
    seed,_=two_arm_step(initial_pair());cycle=[0,1]
    while len(cycle)<5:
        v,=seed[cycle[-1]]-{cycle[-2]};cycle.append(v)
    p={v:elem([0]*k+[1]) for k,v in enumerate(cycle)}
    rows=set()
    for a,b,c in permutations(cycle,3):
        if b not in seed[a] or c not in seed[b]:continue
        assert norm(p[a])==norm(p[b])==norm(p[c])
        # Read two ordered (but individually unoriented) bisector supports.
        e,f={a,b},{b,c}; head,=e&f;tail,=e-f
        via,=seed[tail]-{head};end,=seed[via]-{tail}
        rows.add((tail,end))
        if (a,b,c)==(0,1,4):assert (tail,end)==(0,2)
    assert len(rows)==10
    print('10 ordered seed paths, same centre, 10 ordered comparisons; 01 then 14 gives (0,2)')

if __name__=='__main__':audit()
