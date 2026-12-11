"""External test: do named last-place claims separate the two proposed rows?"""
from check_five_row_depth import inputs, run
from check_live_contact_guard import cliques
from check_guard_row_pairs import row_masks
from check_fixed_guard_capacity import inspect


def last_places(g):
    def common(p): return set.intersection(*(g[i] for i in p))
    return [p for p in cliques(g,2,True) if len(common(p))==3 and common(common(p))==p]

if __name__=='__main__':
    base=dict(inputs())['original']; old=set(range(18)); places=last_places([r&old for r in base[:18]])
    claims=[]
    for flips,capacity in [((1,4,6,8),24),((1,3,6,8),23)]:
        g=[r.copy() for r in base]
        for j in flips:g[18]^={j};g[j]^={18}
        claims.append(sorted(tuple(sorted(p)) for p in places if p<=g[18]))
        print(flips,claims[-1],len(row_masks(g)),run(g)[0],flush=True)
        assert inspect(g,capacity,100000)[0] is True
        if capacity<24:assert inspect(g,capacity+1,100000)[0] is False
    assert len(places)==53 and claims[0]==claims[1]
