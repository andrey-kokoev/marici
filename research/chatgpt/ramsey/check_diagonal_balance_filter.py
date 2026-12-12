"""Necessary tests only. Use R(4,5)=25 to bound a [5,5] graph by 49 sites."""
from itertools import combinations
from check_diagonal_55_filter import family


def signed_product(g, x):
    return [sum(x[j] if j in g[i] else -x[j] for j in g if i != j) for i in g]


def conference(g):
    t = (len(g)-1)//4
    return (len(g) == 4*t+1 and all(len(ns) == 2*t for ns in g.values())
            and all(len(g[i] & g[j]) == t - (j in g[i]) for i,j in combinations(g, 2)))


def balanced_candidates(g):
    # A balanced graph has even total degree n*(n-1)/2 with odd n.
    # The new Y graph has independence number <=4. Apply Turan to its complement.
    for n in range(len(g)+1, 50, 4):
        d = (n-1)//2
        m = n-len(g)
        cross = sum(d-len(ns) for ns in g.values())
        internal = (m*d-cross)//2
        lower = sum(k*(k-1)//2 for k in ((m+i)//4 for i in range(4)))
        if lower <= internal <= m*(m-1)//2-lower:
            yield n


def run():
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    _, h, options = family(seed, (0,1))
    assert conference(seed) and conference(h)
    # For a conference graph S^2 = nI-J. Extend x by zeros. Discarding
    # the squares of the outside entries of Sx gives the following lower bound.
    x = [4,0,2,3,0,1,0,2,3,-2,-2,0,-3,0,-1,-1,-2,4,0,1,-4,1,-2,1]
    den = sum(v*v for v in x)
    for name, g in options.items():
        assert list(g) == list(range(len(x)))
        num = sum(v*v for v in signed_product(g,x)) + sum(x)**2
        assert num > 49*den
        candidates = list(balanced_candidates(g))
        assert candidates == [37,41,45,49]
        print(name, 'conference lower bound:', num, '/', den, 'balance count candidates:', candidates)


if __name__ == '__main__':
    run()
