"""32 -> 34: use extinction of seed-centered closed copies on the eight
as a persistent boundary. The second write may keep zero covers: it is
not required to create a cover. Both writes use one-step legal row counts.
"""
from itertools import combinations
from pathlib import Path
import json
from check_spoke_seed_edge_completion import after
from check_spoke_single_cover_entry import build_to_33, legal, covers, add55, score_rows, finish, verify


def copies(g,A,seed,rows):
    masks = [{i} | (g[i] & A) for i in seed]
    return [r for r in rows if r & A in masks]


def write_before_cover(g,A,seed,last):
    rows = list(legal(g,set(),set()))
    assert not covers(A,rows)
    available = copies(g,A,seed,rows)
    table = list(score_rows(g,A,rows))
    if available:
        pool = [d for d in table if d[1] == 0]
    else:
        pool = [d for d in table if d[1] < 2]
        pool = [d for d in pool if last in d[0]] or pool
    ranked = sorted(pool,key=lambda d:-d[2])
    assert ranked[0][2] > ranked[1][2]
    return ranked[0][0], available, ranked


def audit():
    source, _, A = build_to_33(); seed = set(range(5))
    g = [r-{32} for r in source[:32]]
    r,c,rank = write_before_cover(g,A,seed,31)
    assert len(c)==5 and all(x&A == {0,1,4} for x in c)
    assert all(x&A != {j}|(g[j]&A) for j in seed-{1} for x in c)
    assert len(rank)==240 and [d[2] for d in rank[:2]] == [761,669]
    assert sum(d[0] in c for d in rank)==1 and r in c
    # Each copy, including the selected one, meets the first triangle and
    # misses the second: no two can coexist, even with intervening writes.
    for tri,b in [({0,1,18},True),({2,5,11},False)]:
        assert all((j in g[i])==b for i,j in combinations(tri,2))
        assert all((tri<=x if b else tri.isdisjoint(x)) for x in c)
    assert sorted(d[2] for d in rank if not list(after(g,c,d[0]))) == [523,761]
    h = add55(g,r)
    second,c2,rank2 = write_before_cover(h,A,seed,32)
    assert not c2 and len(rank2)==216
    assert max(d[2] for d in rank2 if d[1]==0)==514
    assert rank2[0][1:3]==(1,635) and rank2[1][2]==583
    out,_ = finish(add55(h,second),A,seed,33)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)] == json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    prev = [ns-{31} for ns in g[:31]]
    wrong,_,earlier = write_before_cover(prev,A,seed,30)
    actual = next(d for d in earlier if d[0]==g[31])
    assert wrong != g[31] and earlier[0][2]==1507 and actual[2]==1000
    print('seed copies 5 -> 0; cover-free scores 761 vs 669; after extinction: 635 vs 583, best without covers 514')


if __name__ == '__main__':
    audit()
