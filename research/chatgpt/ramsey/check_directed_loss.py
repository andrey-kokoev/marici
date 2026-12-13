"""Check the specified [3,k] witnesses. The general proof is in directed_loss.md."""
from itertools import combinations


def check(k):
    m = k - 2
    a, b, c = range(3)
    leaves = tuple(range(3, 3 + m))
    block = tuple(range(3 + m, 3 + 2*m))
    parent = (a, b, c) + leaves
    full = parent + block
    g = {(a, c)} | {(v, l) for v in (b, c) for l in leaves}
    h = g | {(a, b)}

    def violations(sites, yellow):
        return {q for n in (3, k) for q in combinations(sites, n)
                if all((e in yellow) == (n == 3) for e in combinations(q, 2))}

    assert not violations(parent, g) and not violations(parent, h)
    # The reverse distinction still works with one row.
    z = block[0]
    reverse = {(a, z), (b, z)}
    assert not violations(parent + (z,), g | reverse)
    assert (a, b, z) in violations(parent + (z,), h | reverse)
    for cross, certified in [({(l, x) for l in leaves for x in block}, {c}),
                             ({(c, z)} | {(l, x) for l in leaves for x in block[1:]}, set(leaves))]:
        failures = violations(full, h | cross)
        assert failures and set.intersection(*(set(q) for q in failures)) & set(parent[2:]) == certified
        assert (a, b) + block in violations(full, g | cross)
    print(f'[3,{k}]: both templates and reverse test verified')


if __name__ == '__main__':
    for order in (4, 5, 6, 7):
        check(order)
