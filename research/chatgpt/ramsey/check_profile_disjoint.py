"""Check maximum-set obstructions, not existence of arbitrary site weights."""
from itertools import combinations

from check_profile_parity import maximal_independent
from check_profile_reconstruction import bits


def table(m):
    strings = [s for s in range(1 << m) if s.bit_count() % 2 == 0]
    size = len(strings)
    rows = [(1 << size)-1] + [(1 << j) | sum(
        1 << (size+2*i+((s >> i) & 1)) for i in range(m))
        for j, s in enumerate(strings)]
    return strings, rows


def permitted(m):
    strings, rows = table(m)
    q = len(strings)+2*m
    edges = [(i, j) for i, j in combinations(range(q), 2)
             if not any(r >> i & 1 and r >> j & 1 for r in rows)]
    return strings, rows, edges


def graph(q, edges):
    adj = [0]*q
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    return adj


def exhaustive_three():
    strings, rows, edges = permitted(3)
    assert len(edges) == 15
    passed = 0
    for mask in range(1 << len(edges)):
        adj = graph(10, (edges[k] for k in bits(mask)))
        if any(any(not r >> i & 1 and not r & a for i, a in enumerate(adj)) for r in rows):
            continue
        passed += 1
        possible = {t for t in maximal_independent(adj) if all(t & r for r in rows)}
        assert possible <= set(rows)
        assert all(t & u for t, u in combinations(possible, 2))
    print(f'm=3: {1 << len(edges)} twin graphs, {passed} pass row maximality')


def deletion(m):
    strings, rows, edges = permitted(m)
    size = len(strings)
    b, extra = divmod(size-1, m)
    weights = [1]*size + [b + (i < extra) for i in range(m) for _ in range(2)]
    edges.remove((0, size+1))
    adj = graph(len(weights), edges)
    maximal = {t: sum(weights[j] for j in bits(t)) for t in maximal_independent(adj)}
    assert max(maximal.values()) == size
    largest = {t for t, w in maximal.items() if w == size}
    odd = 1 | sum(1 << (size+2*i+(i == 0)) for i in range(m))
    assert largest == set(rows) | {odd}
    missed = [r for r in rows if not r & odd]
    assert missed == [rows[1+strings.index((1 << m)-2)]]
    print(f'm={m}: extra maximum misses rejected set of {(1 << m)-2:0{m}b} (low bit first in graph)')


if __name__ == '__main__':
    exhaustive_three()
    for length in (5, 7, 9):
        deletion(length)
