"""Test all order-nine rows at the unchanged (3,4) target."""
from itertools import combinations
from ramsey_forward_constructor import forward_stages


def audit():
    g = list(forward_stages(3, 4, 2))[-1]
    assert len(g) == 8
    edges = [(i,j) for i,j in combinations(range(8),2) if j in g[i]]
    triples = [t for t in combinations(range(8),3)
               if all(j not in g[i] for i,j in combinations(t,2))]
    no_triangle = no_four = both = 0
    for mask in range(256):
        red = {i for i in range(8) if mask & (1 << i)}
        ok3 = not any(i in red and j in red for i,j in edges)
        ok4 = all(any(i in red for i in t) for t in triples)
        no_triangle += ok3
        no_four += ok4
        both += ok3 and ok4
    assert both == 0
    print(no_triangle, no_four, both)

if __name__ == '__main__': audit()
