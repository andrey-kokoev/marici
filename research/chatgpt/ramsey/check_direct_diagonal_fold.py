"""Exploratory affine doubling and antipodal closure on a marked cycle."""
from itertools import combinations


def folded_cycle(order):
    # Unroll the open path along the marked cycle, doubling each displacement.
    x, d = 0, 1
    positions, steps = [x], []
    for _ in range(order - 1):
        steps.append(d)
        x += d
        positions.append(x)
        d += d
    # Universal cyclic quotient in which the next step equals -initial.
    modulus = d + 1
    contacts = {s % modulus for t in steps for s in (t, -t)}
    return modulus, positions, contacts


def audit():
    n, q, signs = folded_cycle(5)
    first = lambda i, j: (j-i) % n in signs
    assert all(first(x, y) == ((i-j) % 5 in (1, 4))
               for i, x in enumerate(q) for j, y in enumerate(q))
    assert all(len({first(a,b) for a,b in combinations(t,2)}) == 2
               for t in combinations(range(n),4))
    assert signs == {x*x % n for x in range(1,n)}
    # Recover frame from signed neighborhoods, with no stored step labels.
    g = {i: {j for j in range(n) if first(i,j)} for i in range(n)}
    from check_direct_marked_paley_roundtrip import colors
    ref = colors(g, 0, 1)
    assert len(set(ref.values())) == n
    for a in g:
        for b in g[a]:
            inv = {s:i for i,s in colors(g,a,b).items()}
            frame = [inv[ref[k]] for k in g]
            assert frame == [(a+(b-a)*k)%n for k in g]
            assert all(first(i,j)==first(frame[i],frame[j]) for i,j in combinations(g,2))
    print(n, q, sorted(signs), 'all directed frames verified')


if __name__ == '__main__':
    audit()
