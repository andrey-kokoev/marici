"""Direct marked C5 <-> Paley17 experiment; no eight-vertex stage."""
from itertools import combinations

P = 17
R = {i*i % P for i in range(1, P)}
G = {i: {(i+r) % P for r in R} for i in range(P)}
# One choice of embedding relative to the ordered first edge, not a uniqueness claim.
WORD = (0, 1, 3, 7, 8)


def colors(g, a, b):
    c = {i: 2 if i == a else 1 if i == b else 0 for i in g}
    for _ in range(3):
        t = {i: (c[i], tuple(sorted(c[j] for j in g[i]))) for i in g}
        ids = {s: k for k, s in enumerate(sorted(set(t.values())))}
        c = {i: ids[s] for i, s in t.items()}
    return c


ref = colors(G, 0, 1)
assert len(set(ref.values())) == P


def lower(g, a, b):
    by_color = {s: i for i, s in colors(g, a, b).items()}
    return tuple(by_color[ref[i]] for i in WORD)


def lift(seed, fresh):
    """Seed ordered along its cycle from its marked edge; fresh labels in field order."""
    names = dict(zip(WORD, seed, strict=True))
    names.update(zip(sorted(G.keys() - WORD_SET), fresh, strict=True))
    assert len(set(names.values())) == P
    return {names[i]: {names[j] for j in G[i]} for i in G}


WORD_SET = set(WORD)
if __name__ == '__main__':
    assert all(((y in G[x]) == ((i-j) % 5 in (1, 4)))
               for i, x in enumerate(WORD) for j, y in enumerate(WORD))
    assert all(len({j in G[i] for i, j in combinations(q, 2)}) == 2
               for q in combinations(G, 4))
    for a in G:
        for b in G[a]:
            frame = [(a + (b-a)*x) % P for x in G]
            seed = lower(G, a, b)
            assert seed == tuple(frame[x] for x in WORD)
            assert lift(seed, [frame[x] for x in sorted(G.keys()-WORD_SET)]) == G
    seed = tuple('abcde'); h = lift(seed, range(12))
    assert lower(h, *seed[:2]) == seed
    cycles = sum(all(len(G[i].intersection(q)) == 2 for i in q)
                 for q in combinations(G, 5))
    print(f'{cycles} induced pentagons; all 136 directed frames round-trip; rigid ordered edge')
