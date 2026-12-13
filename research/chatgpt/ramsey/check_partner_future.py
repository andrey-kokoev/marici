"""Check two fixed partner comparisons for [3,4]. Strings list Y edges."""
from itertools import combinations, combinations_with_replacement

from check_collective_loss import conflicts


def rows(sites, graph):
    return {''.join(s) for k in range(len(sites) + 1) for s in combinations(sites, k)
            if not conflicts(sites + 'x', graph | {v + 'x' for v in s})}


def check():
    base = {'aq', 'ip'}
    for parent in (base, base | {'ab'}):
        assert not conflicts('abipq', parent)
    for iz in (False, True):
        edges = base | {'az', 'bz'} | ({'iz'} if iz else set())
        for qz in (False, True):
            e = edges | ({'qz'} if qz else set())
            assert bool(conflicts('abiqz', e)) == qz
            for pz in (False, True):
                f = e | ({'pz'} if pz else set())
                assert bool(conflicts('abipqz', f)) == (qz or (iz and pz))
    print('Same partner qz=N. The extension pz=Y separates the assignments.')

    g = set('13 23 04 34 25'.split())
    h = g | {'01'}
    assert not conflicts('012345', h)
    for extra, expected in [(set(), {'145'}), ({'5z'}, {'145', '012'})]:
        graph = g | {'0z', '1z'} | extra
        assert not conflicts('012345z', graph)
        # x and y are fresh labels. Use 6 for z in the sorted-edge checker.
        graph = {e.replace('z', '6') for e in graph}
        legal = rows('0123456', graph)
        assert legal == expected
        for r, s in combinations_with_replacement(legal, 2):
            assert conflicts('0123456xy', graph | {v+'x' for v in r} | {v+'y' for v in s})
        assert {r for r in legal if r in rows('012345', h)} == {'145'}
    print('Only row 012 separates unrestricted tests. H rejects it. Row 145 remains.')


if __name__ == '__main__':
    check()
