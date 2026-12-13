"""Check one proposed loss of information, not a search for a host."""
from itertools import combinations


def violations(uv_y, sites):
    yellow = {'vw', 'wa', 'wx', 'ax', 'bx'}
    if uv_y:
        yellow.add('uv')
    return {frozenset(q) for size in (3, 4) for q in combinations('uvw' + sites, size)
            if all((i+j in yellow) == (size == 3) for i, j in combinations(q, 2))}


if __name__ == '__main__':
    for uv_y in (False, True):
        for s in ('', 'a', 'b', 'ab'):
            before = violations(uv_y, s)
            after = violations(uv_y, s + 'x')
            assert before == ({frozenset('uvab')} if not uv_y and s == 'ab' else set())
            assert after - before == ({frozenset('wax')} if 'a' in s else set())
            assert bool(after) == ('a' in s)
    print('Same link and same new prohibited cliques; different old conflicts.')
