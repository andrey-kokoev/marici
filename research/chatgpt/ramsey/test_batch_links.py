"""Count certified internal writes; also test the limits of forced wiring."""
from itertools import combinations
from ramsey_batch_links import wire_footprints
from ramsey_forward_constructor import forward_stages
from check_square_source_growth import shared_square,spoke_layer,complementing_turn,run


def audit(g,n,target):
    old=set(range(n)); h=[r&old for r in g[:n]]; footprints=[r&old for r in g[n:]]
    result,tr=wire_footprints(h,footprints,target)
    assert result==g
    # A policy write is NOT a clique deduction. Check both signs are locally
    # legal on these two examples; never use this check to select a sign.
    for i,j in tr.copies.keys()|tr.defaults:
        alt=[r.copy() for r in result];alt[i]^={j};alt[j]^={i}
        for k,c in zip(target,(True,False)):
            assert all(any((b in alt[a])!=c for a,b in combinations(q,2)) for q in combinations(range(len(alt)),k))
    return len(tr.forced),len(tr.copies),len(tr.defaults)


def audit_multirow_writes():
    pair,five,eight=forward_stages(3,4,2)
    _,C,U=shared_square(five,(0,1)); a=spoke_layer(eight,C,U); b,_=complementing_turn(eight,C,U)
    observed=[audit(five,len(pair),(3,3)),audit(eight,len(five),(3,4)),audit(a,8,(3,5)),audit(b,8,(4,4))]
    for via,batches in [((3,5),[(14,17),(19,24)]),((4,4),[(20,24)])]:
        _,matrix,_=run(five,(0,1),via)
        for n,end in batches:
            g=[{j for j in range(end) if i!=j and matrix[tuple(sorted((i,j)))]} for i in range(end)]
            observed.append(audit(g,n,(4,5)))
    assert observed==[(3,0,0),(3,0,0),(10,0,0),(36,0,0),(2,1,0),(9,0,1),(6,0,0)]
    return observed


def test_multirow_writes():
    audit_multirow_writes()


if __name__=='__main__':
    print('Forced, copied, default by batch:',audit_multirow_writes())
