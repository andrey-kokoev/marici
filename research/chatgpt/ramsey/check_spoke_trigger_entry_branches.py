"""35 -> 42: use all old contacts for overlap until two disjoint pairs
cover the rows; then use only the marked eight. Separately classify fresh
starts of the eight-overlap rule, stopping on a tie (never breaking it)."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from check_spoke_disjoint_pair_trigger import build_to_35, triggered, after, legal, add55, verify


def advance(g, last, rows, scope):
    p = [x for x in rows if last in x] or rows
    common = lambda x: len(x & g[last] & scope)
    best = max(map(common,p))
    tied = [x for x in p if common(x) == best]
    scored = [(x,list(after(g,rows,x))) for x in tied]
    high = max(len(ls) for _,ls in scored)
    return [(x,ls) for x,ls in scored if len(ls)==high], (len(p),best,sorted(len(ls) for _,ls in scored))


def audit():
    g,_,A = build_to_35()
    old = set(range(len(g)))
    rows = list(legal(g,set(),set()))
    assert not triggered(A,rows)
    [(choice,_)], stats = advance(g,34,rows,old)
    assert stats == (92,12,[42,48])
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    R = json.loads(receipt.read_text())['first_contacts_per_row']
    found = Counter(); orders = []
    for x in rows:
        following = list(after(g,rows,x))
        if not triggered(A,following):
            continue
        h = add55(g,x)
        while following:
            candidates,_ = advance(h,len(h)-1,following,A)
            if len(candidates) != 1:
                break
            (r,following), = candidates
            h = add55(h,r)
        found[bool(following),len(h)] += 1
        if following or len(h) != len(R):
            assert x != choice
            continue
        # Match by old contacts, then verify *every* edge, including links
        # between the seven appended vertices. The old vertices stay fixed.
        order = list(range(len(g)))
        for ns in h[len(g):]:
            j, = [j for j in range(len(g),len(R)) if old & set(R[j]) == old & ns]
            order.append(j)
        assert len(set(order)) == len(h)
        assert all((j in h[i]) == (min(order[i],order[j]) in R[max(order[i],order[j])])
                   for i,j in combinations(range(len(h)),2))
        orders.append(order[len(g):])
        if x == choice:
            assert order == list(range(len(R)))
    assert choice == set(R[35]) and sum(found.values()) == 97
    assert found[False,42] == 2 and found[False,41] == 1
    verify(receipt)
    print('entry',stats,'stop counts (tie, order)',sorted(found.items()),'orders',orders)


if __name__ == '__main__':
    audit()
