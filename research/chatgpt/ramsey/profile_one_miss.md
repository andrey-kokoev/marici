# One rejected class and the two-copy bound through h = 4

**Question:** Can a noncrown record reject just one reduced observation?

**Answer:** Not for h <= 4 (Y order at most 5). In this range every noncrown
realization already has at most two sites per observation. A crown table
admits two sites per observation when the Y order can change.

Use the [copy conditions and notation](profile_copies.md). Fix the orientation
with counts on the row side. A rejected set I is the complement of a row on
the original sites. It is independent, contains a core, and is a union of
whole observation classes. Each site belongs to at least one rejected set.

## Bounds that apply at every order

Every independent set T that meets all maximum independent sets contains a
core K. Thus T is contained in I(K): no site of T has a neighbour in K.
In particular, two distinct rejected sets cannot contain one another. Each
is maximal independent since every outside site has a neighbour in its core.

If a rejected set has size h, it meets every rejected set, since every one
contains a core. It must contain at least **three classes**. For two classes,
column intersection gives a row accepting both, whose rejected set is disjoint
from them. For one class, use a live row accepting it. Thus each class in a
size-h rejected set has at most h-2 sites.

Now suppose a row rejects just one class D. All other rejected sets avoid D:
otherwise they contain D. No maximum independent set M can meet every maximum
independent set. If it did, it would lie in a rejected set by the first
paragraph and equal that set by maximality. But M meets D because D contains
a core, so M would equal D. This contradicts the three-class condition.

Consequently **every maximum independent set has a disjoint maximum partner**.
This uses the complete core family. For a noncrown table, write n for the
number of sites and d for the size of D. Then

    n >= 2h + 1,       3 <= d <= h - 1.

Indeed two disjoint maximum sets give n >= 2h, with equality only in a
bipartite graph. The [bipartite classification and two-site lemma](profile_copies.md)
exclude equality and d <= 2. The upper bound follows from the three-class
condition. Also H = G minus D has independence number at most h-1 since D
meets every maximum set. These bounds exclude h <= 3 without a search.

## Exhaustion for h = 4

Here d = 3 and H has at least six sites. The checker generates triangle-free
H with independence number at most three. It finds none on nine sites, so
none can be larger: either forbidden set in an induced subgraph also occurs
in the whole graph.

To generate H, add one site to a smaller graph. Choose its neighbours from
all independent sets that meet every independent triple. These two tests
exclude exactly the new triangles and independent four-sets. Require the
new site to have minimum degree in the result. This loses no isomorphism
type: delete a minimum-degree site and use induction on the smaller graph.
The generator can repeat an isomorphism type.

Add the three independent sites of D. Their neighbourhoods in H are nonempty
independent sets and together cover H, since D contains a core with row H.
Try unordered triples of neighbourhoods with repetition. The union of any
two must meet every independent triple in H, or the two sites and that triple
would form an independent five-set. These tests exclude every independent
five-set: one using all three new sites is excluded by coverage. The search
does not assume that D itself is minimal.

Check the disjoint partner condition. Then compute all minimal independent
transversals and apply the full incidence tests in `check_profile_copies.py`.
Require H to be a row and all other rows to accept all three sites of D.

| Sites in H | Generated H | Extensions | With partners | Noncrown matches |
|---:|---:|---:|---:|---:|
| 6 | 199 | 5800 | 2024 | 0 |
| 7 | 440 | 3388 | 2172 | 0 |
| 8 | 344 | 0 | 0 | 0 |

These are search counts, not counts of distinct isomorphism types. Run
[check_profile_one_miss.py](check_profile_one_miss.py) with Python assertions
on. This is a finite computational proof, not an Agda formalization.

## Consequence for all classes

Take any class in a noncrown realization with h <= 4. Choose a rejected set
containing it. If that set has size h, the class has at most h-2 sites.
Otherwise the set has at most three sites and, by the result above, at least
two classes. In both cases the class has at most two sites. Thus n <= 2q for
q observations in this orientation. The argument applies in either orientation
separately. For crowns use the [minimum construction](profile_reconstruction.md)
when the Y order is free; the bound does not apply to every original crown graph.

**Follow-up:** At h = 5 a one-class rejection requires three or four sites
in D and at least eleven sites in G. The [five-observation example](profile_five.md)
excludes eleven sites and attains twelve. Its table forces three or more
sites in two classes even if the Y order can change.
