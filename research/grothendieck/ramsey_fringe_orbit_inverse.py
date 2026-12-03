"""Adjacent-root enumeration for independent allowance 3. No graph catalogue."""
from collections import Counter
from itertools import combinations, combinations_with_replacement as cwr, permutations, product


def move(mask, perm):
    return sum(1 << j for i, j in enumerate(perm) if mask >> i & 1)


def cores(k):
    pairs = tuple(combinations(range(k), 2))
    perms = tuple(permutations(range(k)))
    seen = set()
    for bits in range(1 << len(pairs)):
        edges = frozenset(e for i, e in enumerate(pairs) if bits >> i & 1)
        if edges in seen:
            continue
        if any(sum(e in edges for e in combinations(triple, 2)) in (0, 3)
               for triple in combinations(range(k), 3)):
            continue
        group = []
        for p in perms:
            image = frozenset(tuple(sorted((p[i], p[j]))) for i, j in edges)
            seen.add(image)
            if image == edges:
                group.append(p)
        yield edges, group


def graph(k, edges, x, y):
    # Index the roots first, then the core, then the two sorted fringes.
    adj = [0] * (2 + k + len(x) + len(y))
    def join(i, j):
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    join(0, 1)
    for i, j in edges:
        join(2+i, 2+j)
    for a, s in enumerate(x+y, 2+k):
        join(int(a >= 2+k+len(x)), a)
        for i in range(k):
            if s >> i & 1:
                join(a, 2+i)
    for i, s in enumerate(x, 2+k):
        for j, t in enumerate(y, 2+k+len(x)):
            if not s & t:
                join(i, j)
    return adj


def run(n):
    totals = Counter()
    example = None
    for k in range(n-6, min(5, n-2)+1):
        for edges, group in cores(k):
            types = [s for s in range(1 << k) if not any(s >> i & s >> j & 1 for i,j in edges)]
            remaining = n-2-k
            def images(side):
                return [tuple(sorted(move(s, p) for s in side)) for p in group]
            def canonical(x,y):
                return min(tuple(sorted((a,b))) for a,b in zip(images(x),images(y)))
            orbits = Counter()
            for a in range(3):
                b = remaining-a
                if 0 <= b <= 2:
                    for x,y in product(cwr(types,a), cwr(types,b)):
                        orbits[canonical(x,y)] += 1
            for (x,y), multiplicity in orbits.items():
                adj = graph(k,edges,x,y)
                legal = all(any(adj[i] >> j & 1 for i,j in combinations(w,2))
                            for w in combinations(range(n),4))
                totals['raw'] += multiplicity
                totals['orbits'] += 1
                if not legal:
                    continue
                totals['legal'] += 1
                if example is None:
                    example = (k,sorted(edges),x,y)
                for side,fringe in enumerate((x,y)):
                    for idx,s in enumerate(fringe):
                        parts = [x,y]
                        parts[side] = fringe[:idx]+fringe[idx+1:]
                        parent = graph(k,edges,*parts)
                        v = 2+k+idx+(len(x) if side else 0)
                        # Verify deletion on actual adjacency, not just on type lists.
                        compress = lambda m: (m & ((1 << v)-1)) | ((m >> (v+1)) << v)
                        assert parent == [compress(row) for i,row in enumerate(adj) if i != v]
                        support = (1 << side) | (s << 2)
                        start = 2+k+(0 if side else len(parts[0]))
                        for j,t in enumerate(parts[1-side], start):
                            if not s & t:
                                support |= 1 << j
                        assert support == compress(adj[v])
                        totals['marked_checks'] += 1
    print(n,dict(totals), 'first legal (core size, edges, left masks, right masks):',example)
    return totals['legal']


if __name__ == '__main__':
    assert run(8) > 0
    assert run(9) == 0
