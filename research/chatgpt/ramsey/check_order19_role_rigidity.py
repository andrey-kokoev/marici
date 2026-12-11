"""Rigidity of five vertices added to the fixed order-19 prefix.
This is a conditional lemma, not a rule that chooses five as a build target.
Neither a catalogue nor either previous completion is an input.
"""
from itertools import combinations
from check_order19_entry_count import audit as check_entry_count
from check_cone_transversal import build
from check_companion_side_growth import constraints, implications


def rigidity(g):
    # By the entry-count lemma, name two entrants y,z and three nonentrants.
    # In the (1,11) blue chart the two entrants must miss opposite copies:
    # each misses at least one and each copy accepts at most one miss.
    n = len(g)
    assert n == 19
    y, z, x, a, b = range(n, n+5)
    new = (y, z, x, a, b)
    other = (x, a, b)
    V = range(n+5)
    f = {e: e[1] in g[e[0]] for e in combinations(range(n), 2)}
    f.update({(i,j): False for i in (13,14) for j in new})
    f.update({(i,j): False for i in (1,11) for j in (y,z)})
    f.update({(7,y): False, (17,y): True, (7,z): True, (17,z): False})
    # Missing either copy forces both 2 and 6 (no blue triangle in chart).
    # They form a red edge, so the entrants must miss one another.
    assert 6 in g[2] and all(not g[i]&{2,6} for i in (7,17))
    f.update({(i,j): True for i in (2,6) for j in (y,z)})
    f[y,z] = False
    # Missing 9 would force 10 and 18, hence misses at both 1 and 11.
    # Use this implication only on the nonentrants. Leave both entrant--9
    # links unknown. Neither preservation of older copies nor defaults enter.
    f.update({(9,j): True for j in other})
    def obligations(vertices, nonentrants):
        edges = [e for e in combinations(vertices,2) if e not in f]
        cs = constraints(vertices,f)
        for j in nonentrants:
            cs.append(( [((1,j),True), ((11,j),True)], 'nonentrant'))
        return cs, edges

    # Stronger local bound: reserve ONLY the two entrants. Take any two
    # nonentrants x,a. Neither the existence nor the row of b is an input
    # to this contradiction. At most one nonentrant can miss 11.
    cs4, edges4 = obligations(range(b), (x,a))
    assert implications(cs4,edges4,{(11,x): False, (11,a): False}) is None
    # For three nonentrants the two common places and one exception must
    # now be full. Introduce b only after the two-nonentrant deduction.
    cs, edges = obligations(V, other)
    assert 11 in g[9] and g[9]&g[11] == {14,15}
    roles = {(11,x): False, (11,a): True, (11,b): True}
    # The two new common neighbors miss each other and the two old ones.
    # They must cover 18, or all five of a,b,14,15,18 would be blue.
    assert all(j not in g[i] for i,j in combinations((14,15,18),2))
    roles[18,b] = True  # name one that meets 18; no uniqueness assumption
    forced = implications(cs,edges,roles)
    assert forced is not None
    slack = set(edges) - forced.keys()
    assert slack == {(y,x)}
    assert not forced[9,y] and forced[9,z] and not forced[18,a]
    assert not forced[15,y]  # the older copies 11 and 15 agree at y
    # Every other link is necessary. Check sufficiency for each sign of the
    # one free link; neither matrix is used to select any other assignment.
    for sign in (False, True):
        matrix = {**f, **forced, (y,x):sign}
        assert set(matrix) == set(combinations(V,2)) and not constraints(V,matrix)
    return {**f, **forced}, slack


if __name__ == '__main__':
    check_entry_count()
    g, _ = build()
    fixed, slack = rigidity(g)
    print('Free link:', sorted(slack))
    for j in range(19,24):
        print(j, 'must meet', [i for i in range(j) if fixed.get((i,j)) is True])
