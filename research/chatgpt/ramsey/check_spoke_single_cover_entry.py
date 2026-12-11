"""33 -> 34. Enter the first cover phase, not the disjoint-cover phase.
Prefer meeting the most recent vertex and maximize legal immediate writes.
Bitsets index old legal rows; bit j denotes a possible next-row projection.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from check_spoke_first_cover_entry import finish, covers, legal, add55, verify
from check_spoke_outer_seed_neighbors import build_to_33


def score_rows(g,A,rows):
    n = len(g)
    all_bits = (1 << len(rows))-1
    # If the new pair has sign b, an old triangle of sign b forbids
    # exactly the pairs of rows that both link to all three with sign b.
    masks = [sum(1<<i for i in r) for r in rows]
    blockers = []
    for b in (True,False):
        group = []
        for tri in combinations(range(n),3):
            if not all((j in g[i]) == b for i,j in combinations(tri,2)):
                continue
            t = sum(1<<i for i in tri)
            want = t if b else 0
            group.append((t,want,sum(1<<j for j,s in enumerate(masks) if s&t == want)))
        blockers.append(group)
    avoided = [(set(p),sum(1<<j for j,r in enumerate(rows) if not r.intersection(p)))
               for p in combinations(sorted(A),2)]
    for r,m in zip(rows,masks):
        ok = []
        for group in blockers:
            blocked = 0
            for t,want,indices in group:
                if m&t == want:
                    blocked |= indices
            ok.append(all_bits ^ blocked)
        projected = ok[0] | ok[1]
        cv = [p for p,absent in avoided if not projected & absent] if projected else []
        phase = 0 if not cv else 2 if any(p.isdisjoint(q) for p,q in combinations(cv,2)) else 1
        yield r,phase,sum(bits.bit_count() for bits in ok),cv


def audit():
    g,_,A = build_to_33()
    last = 32
    rows = list(legal(g,set(),set()))
    assert not covers(A,rows)
    table = list(score_rows(g,A,rows))
    eligible = [d for d in table if last in d[0]]
    first = sorted((d for d in eligible if d[1] == 1),key=lambda d:-d[2])
    row,_,best,cv = first[0]
    assert best > first[1][2]
    rival = max(eligible,key=lambda d:d[2])
    # Independent SAT check at both sides of the phase boundary.
    for r,phase,count,pairs in [first[0],rival]:
        fresh = list(legal(add55(g,r),set(),set()))
        assert count == len(fresh) and pairs == covers(A,fresh)
    assert rival[1] == 2
    # A first-phase write was already possible one step earlier.
    prev = [ns-{last} for ns in g[:last]]
    earlier = list(score_rows(prev,A,list(legal(prev,set(),set()))))
    assert sum(d[1] == 1 and last-1 in d[0] for d in earlier) == 60
    assert next(d[1] for d in earlier if d[0] == g[last]) == 0
    out,trace = finish(add55(g,row),A,set(range(5)),33)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)] == json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    print('phase counts all/meet last',Counter(d[1] for d in table),Counter(d[1] for d in eligible),
          'phase 1 top two',best,first[1][2],'unrestricted rival',rival[2],
          'winner/rival covers',cv,rival[3])


if __name__ == '__main__':
    audit()
