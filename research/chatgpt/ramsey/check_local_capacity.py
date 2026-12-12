"""Partition rows into independent classes and one class of capacity b.
Run with uv run --with python-sat python check_local_capacity.py.
"""
from collections import Counter
from itertools import combinations
from pysat.solvers import Solver
from check_catalogue_bound import cliques, rejection_depth
from check_continuation import rows
from check_slot_coloring import adjacency
from search_slot_bound import Parent, bits, host_graph


def eligible(p, xs, graph, block, i):
    # A row in the large class must not extend all its host sites together.
    return not all(graph[i] >> a & 1 for a in block) or (
        rejection_depth(p, xs, block + [i]) is not None)


def possible_blocks(p, xs, graph, b):
    # An 11-clique must put at least b+1 members in the large class.
    # The other ten-b classes each have a different fixed host site.
    anchors = [xs.index(x) for x in p.anchors]
    options = list(combinations(range(len(anchors)), b))
    for q in cliques(graph, (1 << len(xs))-1, len(anchors)+1):
        bad = [t for t in combinations(q, b+1) if rejection_depth(p, xs, t) is not None]
        def viable(r):
            block = [anchors[i] for i in r]
            allowed = {i for i in q if eligible(p, xs, graph, block, i)}
            return any(allowed.issuperset(t) for t in bad)
        options = [r for r in options if viable(r)]
        if not options:
            break
    return options


def partition(p, xs, graph, reserved, limit=300):
    anchors = [xs.index(x) for x in p.anchors]
    single = [x for i, x in enumerate(anchors) if i not in reserved]
    block = [anchors[i] for i in reserved]
    b = len(block)
    m = len(xs)
    assert not any(g >> i & 1 for i, g in enumerate(graph))
    with Solver(name='cadical195') as s:
        for k, a in enumerate(single):
            s.add_clause([1 + a + k*m])
        for a in block:
            s.add_clause([1 + a + len(single)*m])
        for i, g in enumerate(graph):
            s.add_clause([1+i+k*m for k, a in enumerate(single) if not g >> a & 1]
                         + ([1+i+len(single)*m] if eligible(p, xs, graph, block, i) else []))
        for it in range(limit):
            if not s.solve():
                return 'impossible', it
            model = set(s.get_model())
            left = (1 << m)-1
            parts = []
            failures = 0
            for k, a in enumerate(single):
                mask = 0
                for i in bits(left & ~graph[a]):
                    if 1+i+k*m not in model:
                        continue
                    bad = graph[i] & mask
                    for _ in range(min(3, bad.bit_count())):
                        failures += 1
                        s.add_clause([-(i+1+k*m), -(bad.bit_length()+k*m)])
                        bad ^= 1 << (bad.bit_length()-1)
                    mask |= 1 << i
                left ^= mask
                parts.append(mask)
            if failures:
                continue
            # Move any additional rows that fit into the independent sets.
            for i in bits(left):
                for k, mask in enumerate(parts):
                    if not graph[i] & mask:
                        parts[k] |= 1 << i
                        left ^= 1 << i
                        break
            rejected = Counter()
            for q in cliques(graph, left, b+1):
                depth = rejection_depth(p, xs, q)
                if depth is None:
                    failures += 1
                    s.add_clause([-(1+i+len(single)*m) for i in q])
                    if failures >= 30:
                        break
                else:
                    rejected[depth] += 1
            if not failures:
                assert all(not graph[i] & mask for mask in parts for i in bits(mask))
                assert left.bit_count()+sum(r.bit_count() for r in parts) == m
                return 'cover', it, [r.bit_count() for r in parts], left.bit_count(), rejected
    return 'unknown', limit


if __name__ == '__main__':
    # The indices in reserved refer to positions in p.omitted, not site labels.
    for index, reserved in [(254, [9, 7, 8, 4, 2]), (39, [3, 5])]:
        p = Parent(host_graph(index), 32)
        xs = rows(p.g)
        graph = adjacency(p, xs)
        assert not any(g >> i & 1 for i, g in enumerate(graph))
        assert next(cliques(graph, (1 << len(xs))-1, 11), None) is not None
        for b in range(2, len(reserved)):
            assert not possible_blocks(p, xs, graph, b)
        result = partition(p, xs, graph, reserved, 1200)
        print(index, 'capacity', len(reserved), result, flush=True)
        assert result[0] == 'cover'
