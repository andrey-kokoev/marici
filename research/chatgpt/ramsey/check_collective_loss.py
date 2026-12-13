"""Check the two observation certificates in collective_loss.md, rule [3,4]."""
from itertools import combinations


G = {'01', '13', '23', '04', '15', '25'}
H = G | {'02'}
P = '1345'


def conflicts(sites, yellow):
    return {''.join(q) for k in (3, 4) for q in combinations(sorted(sites), k)
            if all((i + j in yellow) == (k == 3) for i, j in combinations(q, 2))}


def check():
    sites = '02' + P
    for graph in (G, H):
        assert not conflicts(sites, graph)
    # A row on G; the only passing-side obstruction uses 3,4,5.
    row = {'0z', '2z'}
    assert conflicts(sites + 'z', G | row) == {'345z'}
    assert '02z' in conflicts(sites + 'z', H | row)
    # An N-linked pair on H. Complete both contacts to 1 with N.
    pair = {'3x', '4x', '5y'}
    assert '02xy' in conflicts(sites + 'xy', G | pair)
    blocks = conflicts(sites + 'xy', H | pair)
    assert blocks and all('1' in q for q in blocks)
    # Independent complete-language check: rows and N-linked doubles suffice
    # because a distinguishing clique must use both endpoints of 02.
    def signature(graph):
        rows = {s for k in range(7) for s in combinations(sites, k)
                if not conflicts(sites + 'x', graph | {i + 'x' for i in s})}
        doubles = {(s, t) for s in rows for t in rows if not conflicts(
            sites + 'xy', graph | {i + 'x' for i in s} | {i + 'y' for i in t})}
        return {''.join(sorted(s)) for s in rows}, doubles
    assert signature(G) == signature(H) == ({'34', '45', '345'}, set())
    print('Same full signatures. Row certifies 3,4,5; N-linked pair certifies 1.')


if __name__ == '__main__':
    check()
