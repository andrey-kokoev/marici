"""Exhaustive reverse-witness test for Theorem B, row 4, r=2 and n=3."""
from itertools import combinations


def audit():
    vertices = range(6)
    edges = list(combinations(vertices, 2))
    triangles = {h: sum(1 << edges.index(e) for e in combinations(h, 2))
                 for h in combinations(vertices, 3)}
    covered = fixed_red = 0
    for colouring in range(1 << len(edges)):
        found = False
        for h, mask in triangles.items():
            selected = colouring & mask
            if selected not in (0, mask):
                continue
            found = True
            fixed_red += h == (0, 1, 2) and selected == mask
            # Inverse relation: keep the same colouring and try every reserve.
            for k in h:
                a = set(h) - {k}
                assert a | {k} == set(h) and k not in a
                required = [e for e in combinations(h, 2) if a.intersection(e)]
                assert len(required) == 3
                assert all(bool(colouring & (1 << edges.index(e))) == bool(selected)
                           for e in required)
        covered += found
    assert covered == 32768 and fixed_red == 4096
    # Same colouring, different input witnesses, same forward output.
    h = frozenset((0, 1, 2))
    lifts = [(h-{k}, frozenset({k})) for k in h]
    assert len({a | k for a, k in lifts}) == 1 and len(set(lifts)) == 3
    print(f'{covered} colourings covered; {fixed_red} give fixed red triangle; '
          '3 valid reserve choices for the same triangle in the same colouring')


if __name__ == '__main__':
    audit()
