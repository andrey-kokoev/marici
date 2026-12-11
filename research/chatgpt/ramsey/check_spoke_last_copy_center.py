"""27 -> 28. Copy a seed center on the source. Keep as many legal
seed-copy writes as possible, then minimize overlap with the last row.
Stop copying if another copy would remove the last center."""
from collections import Counter
import json
from pathlib import Path
from check_spoke_seed_neighbor_overlap import build_to_27
from check_spoke_seed_edge_boundary_write import legal, add55, verify
from check_spoke_pair_capacity_drop import pair_count


def copies(g,S,seed):
    out = []
    for i in seed:
        on = {i} | (g[i] & S)
        out.extend((i,r) for r in legal(g,on,S-on))
    assert len({frozenset(r) for _,r in out}) == len(out)
    return out


def choose(g,S,seed,last):
    old = copies(g,S,seed)
    scores = [(i,r,len(copies(add55(g,r),S,seed)),len(r & g[last])) for i,r in old]
    high = max(k for _,_,k,_ in scores)
    if not high:
        return None,scores
    low = min(c for _,_,k,c in scores if k==high)
    winner, = [r for _,r,k,c in scores if (k,c)==(high,low)]
    return winner,scores


def audit():
    g,S,A = build_to_27(); seed=set(range(5))
    row,scores=choose(g,S,seed,26)
    assert Counter((i,k) for i,r,k,c in scores)=={(1,0):8,(1,3):6,(1,6):3,(3,12):3}
    assert sorted(c for _,_,k,c in scores if k==12)==[5,6,6]
    h=add55(g,row)
    stop,remaining=choose(h,S,seed,27)
    assert stop is None and len(remaining)==12 and all(i==1 for i,_,_,_ in remaining)
    # Check a direct obstruction to consecutive copies at the last center.
    for verts,b in [(set.intersection(*(r for _,r,_,_ in remaining)),True),
                    (set(range(28))-set.union(*(r for _,r,_,_ in remaining)),False)]:
        from check_spoke_seed_edge_boundary_write import cliques
        assert cliques(h,verts,3,b)
    whole=list(legal(h,seed,set())); cost=min(len(r&S) for r in whole)
    pool=[r for r in whole if len(r&S)==cost]
    assert len(pool)==4 and all(len(copies(add55(h,r),S,seed))==5 for r in pool)
    pool=[r for r in pool if pair_count(add55(h,r),A)[0]]
    second,=[r for r in pool if len(r)==min(map(len,pool))]
    out=add55(h,second)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)]==json.loads(receipt.read_text())['first_contacts_per_row'][:29]
    verify(receipt)
    prior=[ns-{26} for ns in g[:26]]
    assert g[26] not in [r for _,r in copies(prior,S,seed)]
    assert any(copies(add55(prior,r),S,seed) for _,r in copies(prior,S,seed))
    print('copy scores (center, legal next copies):',Counter((i,k) for i,r,k,c in scores),'next best:',max(k for _,_,k,_ in remaining))

if __name__=='__main__':
    audit()
