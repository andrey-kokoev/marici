"""No translation- and quarter-turn-invariant pair test can repair this placement.

Inputs: the five square-cut corners in the midpoint frame. No fitted labels,
output adjacency matrix, or choice of the other pairs' colors is used.
"""

def turn(p):
    x, y = p
    return -y, x


def orbit(p):
    return {p, turn(p), turn(turn(p)), turn(turn(turn(p)))}


def displacement(a, b):
    return b[0] - a[0], b[1] - a[1]


def check():
    p, q, r, s, a = corners = ((-1, 0), (1, 0), (1, 1), (0, 2), (-1, 2))
    sites = {(0, 0)}.union(*(orbit(c) for c in corners))
    boundary = zip(corners, corners[1:] + corners[:1])
    # The decoder must retain these red edges. If the color depends only
    # on displacement up to a quarter-turn, their complete orbits are red.
    red_steps = set().union(*(orbit(displacement(u, v)) for u, v in boundary))
    witness = ((0, 0), q, r, turn(q))
    assert set(witness) <= sites
    assert all(displacement(u, v) in red_steps
               for i, u in enumerate(witness) for v in witness[i + 1:])
    return witness


if __name__ == '__main__':
    print('Forced red four:', check())
