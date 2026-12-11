"""Fixed-prefix exclusion lemma, not a writer or a global Ramsey bound.
Meet = first class. An entrant misses 1 and 11. Each contradiction below
uses implications between individual contacts. No candidate row is generated.
"""
from itertools import combinations
from check_cone_transversal import build, check_boundaries
from check_companion_side_growth import constraints, implications


def obligations(g, end, fixed, either=()):
    V = range(end)
    f = {e: e[1] in g[e[0]] for e in combinations(range(len(g)), 2)}
    f.update({(i, j): False for j in V[len(g):] for i in (13, 14)})
    f.update(fixed)
    edges = [e for e in combinations(V, 2) if e not in f]
    cs = constraints(V, f)
    # Each such label is an arbitrary nonentrant, not a proposed row.
    for j in either:
        assert (1,j) in edges and (11,j) in edges
        cs.append(( [((1,j),True), ((11,j),True)], 'nonentrant'))

    def conflict(known):
        assert known.keys() <= set(edges)
        assert implications(cs, edges, known) is None, known
    return conflict


def three_misses(g):
    # Four nonentrants all meet 9. Suppose three miss 11. They meet 1.
    # They miss the blue edge 11--13, so two of them (20,21) meet.
    # The third cannot meet both ends (all meet 9). Call a missed end 21.
    x,a,b,c = range(19,23)
    f = {(9,j):True for j in (x,a,b,c)}
    f.update({(i,j):i==1 for i in (1,11) for j in (a,b,c)})
    f[a,b]=True; f[b,c]=False
    conflict=obligations(g,23,f,either=(x,))
    conflict({(a,c):True})
    lone={(a,c):False}  # c now misses both a and b
    conflict({**lone,(x,a):True})  # a and b are now interchangeable
    conflict({**lone,(x,a):False,(x,b):False})


def paired_contacts(g):
    # Under the one-entrant hypothesis there are four nonentrants. They
    # all meet 9. Exactly two (a,b) meet 11, by three_misses and 9--11.
    # Both miss 14 and 15, old common neighbors of that edge, and miss
    # each other. At least one meets 18, else 14,15,18,a,b are all blue.
    y,a,b,c,d = range(19,24)
    assert 11 in g[9] and g[9]&g[11]=={14,15}
    assert all(j not in g[i] for i,j in combinations((14,15,18),2))
    base={(9,j):True for j in (a,b,c,d)}
    base.update({(11,j):j in (a,b) for j in (a,b,c,d)})
    base.update({(1,c):True,(1,d):True,(18,a):True,(1,y):False,(11,y):False})
    # Partition by contact of the entrant with 9. In the miss case the
    # isolated edge in the (9,13) neighborhood forces two additional meets.
    for meets in (False,True):
        f={**base,(9,y):meets}
        if not meets:f[10,y]=f[18,y]=True
        conflict=obligations(g,24,f)
        conflict({(1,a):False}); conflict({(1,b):False})
        conflict({(1,a):True,(1,b):True})


def audit():
    g,_=build(); assert len(g)==19
    check_boundaries(g)
    # Seal 13: a vertex meeting it would miss every old neighbor of 13,
    # hence a blue four. The 14, rare-9, and two-entrant caps are above.
    assert all(len(g[13]&g[i])==4 for i in g[13])
    assert any(all(j not in g[i] for i,j in combinations(q,2)) for q in combinations(g[13],4))
    three_misses(g); paired_contacts(g)
    # Five nonentrants also fail: at most two meet 11, so choose three
    # that miss 11 and any fourth. This contradicts three_misses.
    print('Any five later vertices contain exactly two entrants at (1,11).')
    # Six would contain such a five. Remove an entrant from the six: at
    # most one entrant remains (the prefix cap is two). This five fails.
    print('The fixed prefix permits at most five later vertices.')


if __name__=='__main__':audit()
