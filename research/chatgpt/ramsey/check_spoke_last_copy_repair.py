"""26 -> 27. Repair an unavailable seed copy by changing one source link.
Minimize common first contacts with the last vertex. Check when repair
ceases and exact copying can still leave another copy possible."""
from collections import Counter
from pathlib import Path
import json
from check_spoke_seed_mate_min_write import build_to_26
from check_spoke_last_copy_center import choose, copies
from check_spoke_seed_edge_boundary_write import add55, legal, verify


def repairs(g,S,seed):
    available = {i for i,r in copies(g,S,seed)}
    candidates = []
    for i in seed - available:
        p = {i} | (S & g[i])
        for v in S:
            on = p ^ {v}
            candidates.extend((i,v,r) for r in legal(g,on,S-on))
    return candidates


def audit():
    g,S,_ = build_to_26(); seed = set(range(5))
    options = repairs(g,S,seed)
    assert Counter((i,v) for i,v,r in options)=={(4,0):26}
    assert Counter(len(r&g[25]) for i,v,r in options)=={3:1,4:9,5:12,6:4}
    row, = [r for i,v,r in options if len(r&g[25])==min(len(q&g[25]) for _,_,q in options)]
    for tri,b in [({0,1,13},True),({3,5,10},False)]:
        assert all(((tri-{i})<=g[i] if b else tri.isdisjoint(g[i])) for i in tri)
        assert all((tri<=r if b else tri.isdisjoint(r)) for _,_,r in options)
    h=add55(g,row)
    assert not repairs(h,S,seed)
    second,_=choose(h,S,seed,26)
    out=add55(h,second)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)]==json.loads(receipt.read_text())['first_contacts_per_row'][:28]
    verify(receipt)
    prior=[ns-{25} for ns in g[:25]]
    before=repairs(prior,S,seed)
    assert Counter((i,v) for i,v,r in before)=={(2,7):16,(2,8):82}
    overlaps=[len(r&prior[24]) for _,_,r in before]
    assert any(r==g[25] for _,_,r in before) and len(g[25]&prior[24])==8
    assert min(overlaps)==7 and overlaps.count(7)==12
    print('repair classes 2 -> 1 -> 0; minimum overlap uniquely selects vertex 26')


if __name__=='__main__':
    audit()
