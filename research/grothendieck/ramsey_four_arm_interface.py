"""Exact unmarked-child interface for the established B2 degree-four constructor.

No support search, permutation generation, isomorphism test, or destination catalogue.
Incoming weight counts placements of a fixed labeled B2 with a fixed named root/arms.
The 17 -> 22 constructor is a block step, not a single stay/increase arrow.
"""
from dataclasses import dataclass
from math import factorial

CORE = (122880, 69904, 17544, 34884, 8738, 84112, 74504, 45092, 50242,
        37968, 68356, 13352, 19074, 2257, 4389, 905, 1123)


@dataclass(frozen=True)
class ShapeState:
    representative: tuple[int, ...]  # one fixed representative per key on this slice
    alpha: int


def degree_four_output(weight=1):
    """Return weights on reusable shape states. No marks on the output are required."""
    out = {}
    for extra in (0, 1 << 0, 1 << 15):
        arms = (8746, 17560, 69908, 2118 | extra)
        root = 21
        core = tuple(row | sum(((s >> i) & 1) << (17+j) for j, s in enumerate(arms))
                     for i, row in enumerate(CORE))
        graph = core + tuple(s | (1 << root) for s in arms) + (15 << 17,)
        out[ShapeState(graph, 6)] = 2 * factorial(4) * weight
    return out


def isolate_columns(states):
    """Exact subcolumns of the *next* transfer, not the whole next layer.

    From an isolate-free population the only way to reach a graph with an
    isolate is to add the new label with empty support. Deletion is its inverse.
    Return (stay weight, increase weight) for each of these shape states.
    """
    assert all(all(s.representative) for s in states)
    return {ShapeState(s.representative + (0,), s.alpha + 1): (0, w)
            for s, w in states.items()}


if __name__ == '__main__':
    states = degree_four_output()
    signature = lambda g: (sum(x.bit_count() for x in g)//2, sum(x.bit_count()==4 for x in g))
    rows = [(signature(s.representative), w) for s, w in states.items()]
    assert rows == [((63, 2), 48), ((64, 1), 48), ((64, 2), 48)]
    following = isolate_columns(states)
    assert len(following)==3 and all(v==(0,48) for v in following.values())
    for sig, w in rows: print(*sig, w)
