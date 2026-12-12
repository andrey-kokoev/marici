"""Direct single-carrier branch B. The reference graph is only a test oracle."""
from random import Random

from check_diagonal_forcing import rows
from check_diagonal_route_alternatives import alternate
from check_diagonal_unmarked_replay import scramble, verify_replay
from check_flag_square_entry import entry_row
from check_frontier_diagonal_full_tour import graph, state, up
from check_pivot_reservation_write import Chart, write_chart
from check_source_boundary_write import append_rows
from diagonal_return import entry_marks, parent, regular_parents, unique


def carriers(g, contacts):
    outside = set(range(len(g))) - contacts
    for v in contacts:
        w = g[v] & outside
        if sorted(len(g[i] & w) for i in w) == [0, 1, 1, 2, 2]:
            yield v, {i for i in w if g[i] & w}


def single_entry(g, seed, eight, target):
    # Use the square relation as candidates, not as a committed first row.
    pool, _ = entry_row(g, seed, eight, target)
    omit, = [v for v, _ in carriers(g, pool) if len(g[v] & seed) == 3]
    return pool - {omit}, omit


def prepare_chart(g, seed, eight):
    first, omitted = single_entry(g, seed, eight, (4, 4))
    (carrier, path), = carriers(g, first)
    ends = {v for v in path if len(g[v] & path) == 1}
    end, = [v for v in ends if all(len(g[v] & first) > len(g[u] & first) for u in ends-{v})]
    h = append_rows(g, [first, path])
    p = len(h)-1
    # The third row meets only the carrier in the first row and only the
    # more connected endpoint in the second. Choose the unique shortest row.
    choices = []
    for bits in rows(dict(enumerate(h)), (4, 5)):
        if not bits[p] or bits[p-1]:
            continue
        r = {v for v, bit in enumerate(bits) if bit}
        if r & first == {carrier} and r & path == {end}:
            choices.append(r)
    minimum = min(map(len, choices))
    third, = [r for r in choices if len(r) == minimum]
    q = len(h)
    h = append_rows(h, [third])
    partner, = [v for v in first & g[carrier] & g[omitted] if len(g[v] & first) == 2]
    chart = Chart(p, q, None, (), ((partner, True), (omitted, True)))
    return h, chart, omitted


def construct(g, seed, eight):
    h, chart, _ = prepare_chart(g, seed, eight)
    _, matrix, _ = write_chart(h, chart)
    out = {v: set() for v in set().union(*matrix)}
    for (i, j), yes in matrix.items():
        if yes:
            out[i].add(j)
            out[j].add(i)
    return out


def decode(child):
    keep = unique(regular_parents(child))
    h = {v: child[v] & keep for v in keep}
    mark, = entry_marks(child, h, predict=single_entry)
    eight, tag = parent(h, mark)
    five, _ = parent(eight, mark, tag)
    return mark, five, eight, h


def replay(child):
    mark, five, eight, h = decode(child)
    names = dict(enumerate(five))
    index = {v: i for i, v in names.items()}
    seed = {index[v]: {index[w] for w in ns} for v, ns in five.items()}
    a = up(state(seed, tuple(index[v] for v in mark), None))
    b = up(a)
    result = construct(list(graph(b).values()), set(seed), set(a.sites))
    return verify_replay(names, [graph(a), graph(b), result], (eight, h, child))


def run():
    rng = Random(451)
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            a = up(state(seed, (i, j), None))
            b = up(a)
            h = graph(b)
            g = list(h.values())
            pool, _ = entry_row(g, set(seed), set(a.sites), (4, 4))
            assert len(list(carriers(g, pool))) == 3
            child = construct(g, set(seed), set(a.sites))
            expected = alternate(graph(up(b)), h)
            assert child == expected
            assert next(rows(child, (4, 5)), None) is None
            assert decode(child) == ((i, j), seed, graph(a), h)
            for _ in range(2):
                child = replay(scramble(child, rng))
    print('10 marks: direct B construction, mark recovery, saturation, 20 relabeled B cycles passed.')


if __name__ == '__main__':
    run()
