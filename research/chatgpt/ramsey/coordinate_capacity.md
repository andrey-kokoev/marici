# Coordinate capacity: catalogue host 0, order 22

Run `uv run --with python-sat python check_obstruction_22.py` and
`uv run --with python-sat python check_coordinate_inventory_22.py` here.

## Two old Y edges suffice for the upper bound

For F = {7,13,22,24}, delete F from the 108 complete faces. Each background
has a fixed triangle of each color. Thus a selection uses each background
at most once. Join two backgrounds if they have no common fixed triangle
in at least one color. Any selection of six must form a six-clique.

In each of the 102840 six-cliques, three backgrounds have this property:
each pair shares an N triangle (not necessarily the same triangle), and
all three give Y to both ends of (10,18) or both ends of (10,23). The
three mutual edges must be Y. The three new vertices and those two old
vertices form a Y five-clique. No mutual coloring can avoid it.

Among these two old edges, only (10,18) works for 19824 candidates, only
(10,23) for 49704, and both for 33312. The test checks every old Y edge
outside F. No one edge suffices. This is the unique two-edge cover for
this forced-triple test. The shared N triangles still use other old sites.
`check_cube_22.py` supplies the matching five-row lower bound.

## Transfer tests

Run `uv run --with python-sat python check_capacity_transfer_22.py`.
For this parent, every four-set with exactly one Y edge gives a domain
of capacity at most five. Of 489 nonempty domains, projected pair tests
exclude six in 475. The selected Y edges (10,18) and (10,23) suffice in
two more. The remaining 12 pass the upper bound by exhaustive tests of
projected selections and their lifts. Allow repeated backgrounds when
the projection lacks a fixed triangle in either color. The original
five-row witness makes the bound sharp for the family, not each member.

Of 72 single-coordinate replacements of the original set, one has an
empty domain. Among the 71 nonempty neighbors, pair tests suffice in 54,
one of the two selected edges suffices in five, and exhaustive tests
exclude six in 11 more. Only replacing 7 by 16 permits six. Its domain
has 214 backgrounds. The two largest domains also have capacity six:

| Free labels | Six legal simultaneous rows |
|---|---|
| 13,16,22,24 | 2679544, 651622, 502098, 1680952, 3254379, 3264622 |
| 5,22,23,24 | 3745983, 1149166, 1677938, 3797492, 2749112, 4155490 |
| 16,22,23,24 | 3684785, 3195640, 2695406, 2742866, 1175908, 1272850 |

For all three domains, no seven projected backgrounds have all six-member
subsets legal. This necessary test avoids a seven-row coloring search.
The two largest sets induce Y paths, but their domains contain one and
three host anchors respectively. Neither domain is tight as a whole.

## Exchange 7 for 16

Run `uv run --with python-sat python check_exchange_22.py`. Write A for
D(7,13,22,24) and B for D(13,16,22,24). Their intersection has 920 rows.
Of the 214 B faces, 46 contribute all 16 rows to A, 23 contribute eight,
and 145 contribute none. The exchange changes membership, not the rules
for coloring a fixed set of rows.

There are 2203 legal sixes after projection of B. Each uses background
364646 or 493906. Of these sixes, 1945 use one and 258 use both. Neither
face meets A. Background 364646 gives Y to 2 and 21; free choices of Y
at 7 and 13 would complete a five-clique with the incoming vertex.
Background 493906 gives Y to 1,4,8; Y at 7 alone would be illegal.
Three full six-row witnesses have no common background. Thus two whole
B faces are necessary and sufficient to remove all sixes. Removing these
32 rows leaves capacity exactly five, with five rows of the first witness.

Only ten projected sixes have just one face disjoint from A. None permits
a full lift with the other five rows in A. The first witness has exactly
four rows in A, so two outside rows are necessary and sufficient within B.

Three fixed Y triangles give independent tests. For each of (1,4,8),
(1,4,18), (1,4,21), every projected six contains a row giving Y to all
three vertices. That row must give N to 7. Different triangles can select
different rows. This explains why freedom at 7 excludes these sixes; it
does not prove that freedom at 16 alone implies capacity six.

## Keep anchors 36 and 17 in B

Run `uv run --with python-sat python check_anchor_faces_22.py`. The
intersection A and B has capacity four: none of its 375 projected fives
lifts, and (102758,1148472,257208,3246187) is legal. In B, keep both
anchor faces. Thirteen legal fives are disjoint outside those faces, so
at least 13 other faces must go to reach capacity four. Removing 15
suffices. The script prints the deletion list and a surviving four.

For capacity two the unique largest union of whole B faces that keeps both
anchors has 103 faces (1648 rows). Within B it is exactly the condition
`Y(23) and (Y(0) or (Y(3) and Y(4)))`. Each face has capacity one.
Exclude 21 faces that form a legal triple with the two required faces.
Forbid each pair that forms a legal triple with one required face. MaxSAT
then gives an upper bound of 105 faces. Add verified legal triples within
the proposed solution as further exclusions. The next optimum is 103 and
has no projected triple. Exclude this solution: the relaxed optimum falls
to 102. This proves uniqueness within this family.

Split at site 0. The 1264 rows on the N side share N(0,8,21) and
Y(3,4,23). The 384 rows on the Y side share N(9,12,20) and Y(0,6,19).
Use these triangle conditions alone on all 41982 rows. They select 7096
and 2343 rows, respectively. They are disjoint at 0. Each has capacity
one because either mutual color completes a five-clique. Their anchors
are 36 and 17, respectively, so their union has capacity two. This is a
partial cover. It leaves 32543 rows and a budget of 18 if both are used.

## Limits of a cover by whole four-coordinate domains

Of 7315 coordinate sets, 933 have no complete face. The union of the
remaining domains misses 18 of 41982 legal rows. Exactly 60 rows occur
in only one domain. Two domains attain the maximum size of 5328 rows.

The 20 distinct omitted host rows can coexist. Any cover of cost 20 must
count each anchor exactly once, and each block must have capacity equal
to its anchor count. Reject nonempty domains without anchors. Reject a
candidate if one more row can coexist with all its anchors, allowing any
legal mutual coloring. For a single anchor also reject any compatible
pair in the domain, including repetitions. This leaves 124 verified
capacity-one domains, 32 two-anchor candidates and 5 three-anchor
candidates. Their union has 24899 rows and misses anchors 25 and 40.
The latter two groups need further tests. The exclusion applies to whole
domains, not to subdivisions or blocks that include additional anchors.
