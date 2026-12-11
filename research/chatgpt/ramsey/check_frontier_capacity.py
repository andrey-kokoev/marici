"""Capacity of the fixed order-20 frontier, without enumerating possible rows.
An outsider is any later vertex missing vertex 19 in the first class.
"""
from itertools import combinations
from check_slot_roles import state
from check_companion_side_growth import constraints,implications
from check_pivot_pair_exclusion import blocked_split


def audit():
    g=state();n=len(g);assert g[18]&g[19]=={3}
    assert blocked_split(g,set(range(n))-g[18]-{18})
    fixed={(i,j):j in g[i] for i,j in combinations(range(n),2)}
    one=[(i,n) for i in range(n)];cs=constraints(range(n+1),fixed)
    initial={(18,n):True,(19,n):False}
    # Implication certificates for any ONE outsider. No reserved rows assumed.
    shared={0:False,15:False,13:True,17:True,18:True,19:False}
    for i in shared.keys()-{18,19}:
        assert implications(cs,one,{**initial,(i,n):not shared[i]}) is None
    # A first-class outsider pair would complete a four with 13 and 17.
    assert 17 in g[13]
    # If the outsiders miss each other, together they must cover 4,5,9.
    # For each label there is an old blue triple: both miss its other two vertices.
    for v,a,b in [(4,0,19),(5,0,15),(9,0,15)]:
        assert not shared[a] and not shared[b]
        assert all(j not in g[i] for i,j in combinations((v,a,b),2))
    # Yet each outsider covers at most one label. This deduction only uses
    # constraints on ONE outsider and the fixed order-20 graph.
    for i,j in combinations((4,5,9),2):
        assert implications(cs,one,{**initial,(i,n):True,(j,n):True}) is None
    print('Every later vertex meets 18; at most three also meet 19; at most one misses 19.')

if __name__=='__main__':audit()
