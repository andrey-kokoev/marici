"""First covering pair starts the suffix at order 34. While a row can
miss the entire seed, prefer that class and maximize immediate successors.
Then apply the whole-graph / eight overlap rule. No order or receipt in
selection; an empty set of legal rows is a stop, not a covering signal."""
from itertools import combinations
from pathlib import Path
import json
from check_spoke_seed_miss_hub_write import build_to_34
from check_spoke_disjoint_pair_trigger import covers, triggered
from check_spoke_trigger_entry_branches import advance, legal, after, add55, verify


def finish(g,A,seed,last):
    trace = []
    rows = list(legal(g,set(),set()))
    while rows:
        assert covers(A,rows)
        blank = [r for r in rows if not r & seed]
        if blank:
            scored = [(r,list(after(g,rows,r))) for r in blank]
            high = max(len(ls) for _,ls in scored)
            (row,rows), = [(r,ls) for r,ls in scored if len(ls)==high]
            mode = 'miss seed'
        else:
            small = triggered(A,rows)
            scope = A if small else set(range(len(g)))
            candidates,_ = advance(g,last,rows,scope)
            (row,rows), = candidates
            mode = 'eight' if small else 'whole'
        trace.append((row,mode))
        last = len(g)
        g = add55(g,row)
    return g,trace


def audit():
    g,_,A = build_to_34()
    seed = set(range(5)); V = set(range(33))
    h = [r & V for r in g[:33]]
    old = list(legal(h,set(),set()))
    assert not covers(A,old)
    rows = list(legal(g,set(),set()))
    pairs = covers(A,rows)
    assert set(pairs) == set(map(frozenset,[(4,5),(5,6),(5,7)]))
    blocked = [x for x in old if any(not x & p for p in pairs)]
    for tri,sign in [({1,9,20},True),({3,4,5},False)]:
        assert all((j in h[i]) == sign for i,j in combinations(tri,2))
        assert all(tri <= r if sign else tri.isdisjoint(r) for r in [g[-1],*blocked])
    out,trace = finish(g,A,seed,33)
    chosen = trace[0][0]
    wrong, stats = advance(g,33,rows,set(range(34)))
    (wrong_row,_), = wrong
    assert wrong_row != chosen and stats == (166,11,[39,47])
    assert len(chosen & g[33]) == 7
    scores = sorted(sum(1 for _ in legal(add55(g,r),set(),set())) for r in rows if not r & seed)
    assert len(scores)==19 and scores[-2:] == [114,127]
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)] == json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    print('blocked old rows',len(blocked),'best whole overlap',stats,'seed-miss top scores',scores[-2:],
          'phases',[mode for _,mode in trace])


if __name__ == '__main__':
    audit()
