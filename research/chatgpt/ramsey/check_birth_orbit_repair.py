"""Flip one whole orbit under exchange of the two seed ends, fixing old edges."""
from itertools import combinations
from check_lift_link_repair import X, edge, extension_capacity


def exchange(x):
    if x == 10:
        return x
    return (x//5)*5 + (1-x%5)%5


if __name__ == '__main__':
    pending = {p for p in combinations(X, 2) if p[1] >= 5}
    improvements = []
    while pending:
        p = min(pending)
        orbit = {p, tuple(sorted(map(exchange, p)))}
        pending -= orbit
        k = extension_capacity(lambda i,j: edge(i,j) ^ (tuple(sorted((i,j))) in orbit))
        if k != 'illegal' and k > 3:
            improvements.append((sorted(orbit), k))
    print(improvements)
    assert improvements == [([(3,5), (3,6)], 4)]
