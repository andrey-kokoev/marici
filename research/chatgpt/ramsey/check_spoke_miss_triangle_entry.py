"""31 -> 32. Keep the first-contact pairs cover-free. Complete the first
triangle of miss covers while adding as few miss covers as possible, then
maximize the number of immediate legal writes. Score miss covers by sign
reversal: a first contact in the reversed graph is a miss in the original.
"""
from itertools import combinations
from pathlib import Path
import json
from check_spoke_seed_head_corner_exit import build_to_31
from check_spoke_seed_copy_exhaustion import write_before_cover, covers, score_rows, legal, add55, finish, verify


def triangles(A,pairs):
    return [t for t in combinations(sorted(A),3) if all(frozenset(e) in pairs for e in combinations(t,2))]


def local(g,A):
    V = set(range(len(g)))
    rows = list(legal(g,set(),set()))
    neg = [V-r for r in rows]
    old = covers(A,neg)
    assert old and not triangles(A,old) and not covers(A,rows)
    dual = [V-ns-{i} for i,ns in enumerate(g)]
    positive = score_rows(g,A,rows)
    negative = score_rows(dual,A,neg)
    scores = []
    for (r,phase,count,_),(s,_,dual_count,cv) in zip(positive,negative):
        assert s==V-r and count==dual_count
        if count and phase == 0 and triangles(A,cv):
            assert set(old) <= set(map(frozenset,cv))
            scores.append((r,len(cv)-len(old),count))
    smallest = min(k for _,k,_ in scores)
    finalists = sorted([(r,c) for r,k,c in scores if k==smallest],key=lambda d:-d[1])
    assert finalists[0][1] > finalists[1][1]
    return finalists, len(scores), smallest


def audit():
    g,_,A = build_to_31(); seed = set(range(5)); V = set(range(len(g)))
    prev = [ns-{30} for ns in g[:30]]
    assert not covers(A,[set(range(30))-r for r in legal(prev,set(),set())])
    old = {frozenset(e) for e in [(0,3),(3,4),(2,4)]}
    assert set(covers(A,[V-r for r in legal(g,set(),set())])) == old
    finalists,eligible,added = local(g,A)
    assert (eligible,added)==(78,1) and [c for _,c in finalists]==[1000,515]
    row = finalists[0][0]
    for r,c in finalists:
        ls = list(legal(add55(g,r),set(),set()))
        assert c == len(ls) and not covers(A,ls)
        assert set(covers(A,[V-x for x in ls])) == old|{frozenset({2,3})}
    blocked = list(legal(g,{2,3},set()))
    assert len(blocked) == 18
    for t,b in [({2,3,13},True),({16,17,27},False)]:
        assert all((j in g[i]) == b for i,j in combinations(t,2))
        assert all(t<=x if b else t.isdisjoint(x) for x in [row,*blocked])
    h = add55(g,row)
    for last in [31,32]:
        next_row,_,_ = write_before_cover(h,A,seed,last)
        h = add55(h,next_row)
    out,_ = finish(h,A,seed,33)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)] == json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    print('triangle candidates',eligible,'minimum added covers',added,'finalists', [c for _,c in finalists])


if __name__ == '__main__':
    audit()
