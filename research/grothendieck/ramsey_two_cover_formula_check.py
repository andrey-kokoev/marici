"""Independently check the two-cover formula and rooted orbit gcd for n=4..8.
Run: uv run --with igraph python ramsey_two_cover_formula_check.py"""
from math import comb, factorial, gcd
import igraph as ig

level = {()}
for n in range(9):
    nxt = set(); count = divisor = 0
    for edges in level:
        g = ig.Graph(n, edges)
        ind = [0]
        for v in range(n):
            nb = sum(1 << j for j in g.neighbors(v))
            ind += [s | 1 << v for s in ind if not s & nb]
        if n >= 4 and max(s.bit_count() for s in ind) == n-2:
            count += factorial(n)//g.count_automorphisms()
            for root in range(n):
                colors = [int(j == root) for j in range(n)]
                divisor = gcd(divisor, factorial(n-1)//g.count_automorphisms(color=colors))
        if n < 8:
            for s in ind:
                h = g.copy(); h.add_vertices(1)
                h.add_edges([(j,n) for j in range(n) if s >> j & 1])
                nxt.add(tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist())))
    level = nxt
    if n >= 4:
        q = n-2
        assert count == comb(n,2)*(4**q + 3**q - (3*q+8)*2**(q-1) + 2*q+2)
        assert divisor == (n-1)//gcd(n-1,4)
        print(n, count, divisor, count//divisor)
