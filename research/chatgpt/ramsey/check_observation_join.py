"""Verify two different splits of one directed loss under [3,4]."""
from itertools import combinations

from check_collective_loss import conflicts


P = frozenset('defgij')
G = set('ad af be bg dj ej fi gi dg ef ij'.split())
H = G | {'ab'}


def extensions(s):
    # A rejecting Y triangle on H must use ab. No proposal joins both in Y.
    for n in range(len(s) + 1):
        for y in combinations(sorted(s), n):
            edges = G | {'az', 'bz'} | {v + 'z' for v in y}
            if not conflicts('abz' + ''.join(s), edges):
                yield frozenset(y)


def check():
    assert not conflicts('abdefgij', G) and not conflicts('abdefgij', H)
    assert not list(extensions(P))
    for v in P:
        assert list(extensions(P - {v}))
    for left, right in [('deij', 'fgij'), ('dei', 'dfgj')]:
        a, b = frozenset(left), frozenset(right)
        assert a | b == P
        u, v = list(extensions(a)), list(extensions(b))
        assert u == [frozenset('i')] and v == [frozenset('j')]
        agree = u[0] & b == v[0] & a
        assert agree == (a & b == {'d'})
        if agree:
            assert conflicts('abdefgijz', G | {'az', 'bz', 'iz', 'jz'}) == {'ijz'}
        print(left, right, 'mixed triangle' if agree else 'no common assignment')


if __name__ == '__main__':
    check()
