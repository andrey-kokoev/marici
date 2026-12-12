"""Keep the frontier and reflection operands distinct; count their possible shared eights."""
from collections import Counter
from itertools import combinations
from check_frontier_local_writes import write_step
from check_color_selected_moves import trial, key
from check_shared_eight_join import placements


def census(sites, y, k, sign):
    bad = [frozenset(q) for q in combinations(sites, k)
           if all(y(i,j) == sign for i,j in combinations(q,2))]
    return Counter(sum(y(i,j) for i,j in combinations(q,2))
                   for q in combinations(sites,8) if not any(b.issubset(q) for b in bad))


if __name__ == '__main__':
    peak,e,_ = trial(True)
    y = lambda x,z: e[key(x,z)]
    assert sum(y(i,j) for i,j in combinations(peak[:8],2)) == 12
    p = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for tag,k,n in [(None,4,8),(5,5,13)]:
        p,stats = write_step(p,(0,1),tag,k,n); assert stats[-1] == 0
        if n == 8:
            assert sum(map(len,p.values())) == 20
            # Frontier labels -> historical square-fixture labels. This fixes the
            # directed edge, not the order. Compare all 28 observations.
            perm=(0,1,4,2,3,5,6,7); diffs={1,5,8,12}
            for a in placements(13,diffs):
                assert all((j in p[i]) == ((a[perm[i]]-a[perm[j]])%13 in diffs)
                           for i,j in combinations(range(8),2))
    assert census(tuple(p),lambda i,j:j in p[i],4,False) == {10:13,11:52}
    assert census(peak,y,3,True) == {10:34,12:17}
    print('Different eights: frontier 10 Y edges; reflection 12. Both support censuses passed.')
