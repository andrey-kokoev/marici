# When two sites per observation suffice

**Question:** Can we use at most two sites per reduced observation when the
Y order is free? **Answer:** Yes for every bipartite N realization. The same
conclusion holds if the contact graph has exactly two maximum independent
sets, or if any record misses just two original sites. In general, [two
sites do not suffice](profile_five.md).

## Scope and notation

Use the [reconstruction criterion](profile_reconstruction.md), including its
orientation and exclusions. The full initial grade-one relation is required.
Every two rows intersect, every two columns intersect, and no row or column
is universal. Use G for the triangle-free N graph and h for its independence
number. In this note a maximum set means a maximum independent set of G.
A core K is a minimal independent set meeting all maximum sets. For each core,

    U(K) = neighbours of K,     I(K) = V minus U(K).

The set U(K) is the row before column reduction. It meets every edge, so I(K)
is independent and contains K. Every vertex occurs in some U(K) and in some
I(K). There are no isolated sites. No single vertex meets all maximum sets:
otherwise it is a singleton core, and its neighbours form an independent
vertex cover by triangle exclusion. The two sides are then independent. A
maximum set containing that vertex must lie entirely on its side, since all
sites on the opposite side are its neighbours. Thus its side is the unique
maximum set. Every site on that side is now a singleton core. To cover all
edges each must be adjacent to the entire opposite side, making its columns
universal. This is excluded.

Call a table a **crown table** if, after permutations, it has zeros on the
diagonal and ones everywhere else. In this scope its order q is at least 3.
The [two-copy construction](profile_reconstruction.md) uses exactly 2q sites
under [q+1,3]. Each observation must have at least two sites, so this is
optimal. The new realization need not preserve h or the original weights.

## Lemma 1. Exactly two maximum sets force a crown table

Write L and R for the two maximum sets. They are disjoint, since no site
belongs to every maximum set. The cores are exactly the nonadjacent pairs
with one endpoint on each side. Form a bipartite graph H on L and R whose
edges are these **noncontacts**. Each vertex of L or R has a neighbour in H:
if not, it belongs to U(K) for every core.

Each component of H is complete bipartite. Indeed, on a path x-y-z-w of H,
use the middle pair {y,z} as a core. Both endpoints x,w belong to I({y,z}):
each is on the same side as one core site and has no contact with the other.
Independence forces xw to be in H. Shorten odd paths repeatedly.

For a core in component i, its missed sites on L and R are precisely that
component. Suppose d lies outside L and R. Maximality of L and R gives d a
neighbour on each side in G. Triangle exclusion puts all these neighbours in
one component i of H. Thus d can occur in U(K) only for cores from i. A site
of i never occurs in U(K) for those cores. The two columns are disjoint, a
contradiction. Hence there are no other sites. Components of H give exactly
the reduced classes, and each row misses just its own component.

## Lemma 2. A bipartite realization has exactly two maximum sets

Fix sides L,R. For any two maximum sets, intersect their L parts and unite
their R parts. This gives an independent set. The opposite operations also
give an independent set. The two sizes add to 2h, so both results are maximum.
Iterate the first operation. The intersection of all L parts is empty since
no vertex is compulsory by itself. Thus R is maximum. Exchanging sides proves
the same for L. Both have size h. There is a perfect matching: any subset of
L with fewer neighbours than its size could replace its neighbours in R and
increase h (Hall's condition). Label matched pairs l_i,r_i. Every maximum
set takes exactly one site of each pair.

Suppose a mixed maximum set S takes left sites at indices A and right sites
at indices B, both nonempty. If its complement is independent then G has no
edges between the two index blocks A and B. A core's neighbourhood must
cover every edge. In a disconnected graph this is impossible: a minimal
independent transversal lies in one component. Indeed, if the restriction to
no component meets all its local maximum sets, combining disjoint local
maximum sets avoids the transversal. There are no isolated sites. Thus G
is connected and there must be an edge l_j r_i outside S, j in B, i in A.

The pair {l_i,r_j} in S is a core. Avoiding it would force both endpoints of
the outside edge into a maximum set. Its neighbourhood lies outside S and
must cover every matched edge. It therefore contains the entire complement
of S. In particular l_i is adjacent to every r_a with a in A, and r_j is
adjacent to every l_b with b in B.

Now any maximum set taking even one l_b with b in B must omit r_j, take l_j,
omit r_i, take l_i and then omit all r_a with a in A. Therefore it cannot
avoid {l_a,r_b} for **any** a in A and b in B. Every such pair is a core.
Repeat the matched-edge argument for each pair. This gives all contacts
within each index block between its left and right sites. Every core must
meet L, R and S. If it meets S at l_a, its right site must be in B by these
contacts. If it meets S at r_b, its left site must be in A. Thus every core
is one of the displayed pairs and every row equals the complement of S.
This contradicts the exclusions. There is no mixed maximum set. Apply Lemma 1.

## Lemma 3. Two missed sites force a crown even without bipartiteness

First h >= 3. Otherwise each I(K) has size two by the reconstruction lower
bound, and is itself maximum. These pairs intersect one another because each
contains a core. Pairwise intersecting distinct pairs either share a site
(which never appears in a row) or form a triangle of pairs (three independent
sites in G). Neither is possible at h=2.

Suppose I(K)={u,v}. Neither singleton is a core, so K={u,v}. Every maximum
set contains one of u,v and cannot contain both: a set containing both lies
in I(K). A maximum set containing u must take its remaining sites from the
neighbours of v that are not neighbours of u. All of these sites are mutually
nonadjacent by triangle exclusion. Thus it must take them all. This gives at
most one maximum set containing u. The same holds for v, and both choices
occur because neither vertex is compulsory. Apply Lemma 1.

**Consequence.** In any noncrown realization each lifted row complement has
at least three sites. If a noncrown row misses just one reduced observation,
that class requires at least three copies in this orientation. This is a
conditional lower bound, not an example of such a realization.

## The nonbipartite case is not empty

Take the Petersen graph: the ten sites are pairs of five labels and N means
disjoint. There is no N triangle. The maximum independent sets are the five
stars of four pairs through a fixed label. Indeed a pairwise intersecting
family of pairs without a common label fits in a triangle. To meet all five
stars an independent family must cover all labels, so the cores are the five
whole stars. Each row accepts the six pairs avoiding its label. Each column
accepts the three labels outside the pair. Any two rows and any two columns
intersect. All ten columns are distinct. Thus [5,3] gives a noncrown table
with **one** site per observation. Lemma 2 cannot settle all tables.

## Checks and limits

[check_profile_copies.py](check_profile_copies.py) enumerates all 139,729
labelled triangle-free graphs on one through seven sites. It tests the
reconstruction hypotheses from independent sets, all minimal transversals and
edge coverage. All 60 graphs in scope are bipartite and give crown tables.
A separate test of the 4,096 bipartite graphs on two sides of size four with
a specified matching finds 45 in scope, all with the predicted form. It also
checks the Petersen example against explicit minimal words. These are finite
checks of graph statements, not Agda proofs or a bound on larger searches.

**Follow-up:** [One rejected class](profile_one_miss.md) excludes that case
for noncrown tables through h = 4 and proves the two-copy bound in this range.

**Counterexample:** [A five-observation table](profile_five.md) at h = 5
requires three sites in each of two classes. The transpose fails the
antichain test.
