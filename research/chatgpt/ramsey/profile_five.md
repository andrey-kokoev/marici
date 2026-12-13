# A five-observation table needs twelve sites

**Question:** Can every realizable table use at most two sites per reduced
observation if we can change the Y order?

**Answer:** No. The table below needs three sites in each of two specified
classes. Its minimum total is 12, not 2q = 10. The first result follows
from the table and a checked witness. The exact total also uses a finite
exclusion of eleven sites.

Use the [reconstruction hypotheses](profile_reconstruction.md): ordinary
active [h+1,3], the complete initial core family, grade one, no extra filters,
pairwise intersection on both sides, no universal row or column. The problem
prescribes reduced incidence, not weights. Allow arbitrary coordinate cuts.

## Table and lower bounds

    A B C D E     rejected classes
    0 1 1 1 1     A
    1 0 1 1 1     B
    1 1 0 0 1     C,D
    1 1 0 1 0     C,E

Every two rows intersect, and every two columns intersect. No two rows or
columns are equal. The table is not a crown. With counts on the other side,
the transposed row for C is supported on {1,2}, strictly inside the row for
D on {1,2,4}. The [antichain test](profile_reconstruction.md) rules out this
orientation for any number of sites. Thus the displayed orientation is forced.

By the [two-site rejection lemma](profile_copies.md), each noncrown rejected
set has at least three original sites. Apply this separately to A and B.
Every realization needs at least three copies of each. This argument does
not depend on a search limit or a fixed Y order.

The [one-class bounds](profile_one_miss.md) give h >= 5 and n >= 2h+1, so
n >= 11. Thus even the weaker bound n <= 2q fails. At n = 11 we must have
h = 5 and |A| in {3,4}. The search below excludes both choices.

## A witness at [6,3]

Number the sites 0 through 11. List only larger N neighbours for each site.
All remaining pairs have contact Y.

    0: 1 2 5 11       3: 4 10       6: 7 11      9: -
    1: 3 9            4: 11         7: 8 9      10: -
    2: 4 10           5: 6 9        8: 10 11    11: -

The five observation classes are

    A = {9,10,11}    B = {0,3,7}    C = {1,8}    D = {2,6}    E = {4,5}.

There is no N triangle. There are eight maximum independent sets, each of
size five. The full list of minimal independent sets meeting all eight gives:

| Core K | Sites outside the neighbourhood of K | Singleton demands |
|---|---|---:|
| 9,10,11 | 9,10,11 | 9 |
| 0,3,7 | 0,3,7 | 9 |
| 1,2,6 | 1,2,6,8 | 8 |
| 4,5,8 | 1,4,5,8 | 8 |

Each rejected set is independent. Thus no two-site minimal demand remains.
The last two cores are proper subsets of their rejected sets. Identifying
cores with rejected sets would lose this example. Read all counts and leave
the demand bits unread. The 34 minimal words give exactly the displayed table.
[check_profile_five.py](check_profile_five.py) checks the graph, complete
core family, words, classes and transpose without using the Rust search.

## Exclude eleven sites

[check_profile_five.rs](check_profile_five.rs) tests a broader condition:
any noncrown table with a record rejecting exactly one class A of the specified
size. Put H = G minus A. Its independence number is at most four because A
contains a core and must meet every maximum set of G.

1. Generate triangle-free H with no independent five-set. Add a site whose
   neighbours are independent and meet every independent four-set. Require
   the new site to have minimum degree in the result. Deleting a minimum-degree
   site proves coverage by induction. Remove duplicates only after testing
   an adjacency-preserving bijection. Degree signatures only group candidates.
2. Add the independent sites of A. Their nonempty neighbourhoods are independent
   sets of H covering H. Use unordered choices with repetition. For every
   subset S of the added sites, let W be the sites of H adjacent to none of S.
   Reject if |S| + alpha(H[W]) > 5. This tests all ways to form a larger set.
3. Require an independent five-set and a disjoint partner for every such set.
   Test every independent transversal T of the maximum sets. Its rejected set
   must be independent. This test is equivalent to testing every core: T
   contains a core K, and T lies in its rejected set I(K). If I(K) is
   independent, I(K) is contained in I(T), while K inside T gives the reverse
   inclusion. Hence the rejected sets are the same.
4. Test the intersection and live-column conditions on the distinct rejected
   sets. Require A itself to occur and all other rejected sets to avoid A.
   Require two distinct rejected sets to overlap. Otherwise they partition the
   sites, and reduction gives a crown. Exclude rejected sets of size below
   three by the two-site lemma.

| Sites in H | Sites in A | H types | Extensions | With partners | Matches |
|---:|---:|---:|---:|---:|---:|
| 7 | 4 | 71 | 313618 | 36226 | 0 |
| 8 | 3 | 179 | 28030 | 7711 | 0 |
| 9 | 3 | 290 | 21296 | 8573 | 8 |

The last line is a positive control, not an enumeration of all twelve-site
realizations. Extensions can repeat an isomorphism type. The eight matches
need not have the same table. The first two lines complete the lower bound.
These are finite computational checks, not Agda proofs.

    python -B check_profile_five.py
    rustc --edition=2021 -O check_profile_five.rs -o /tmp/check_profile_five
    /tmp/check_profile_five

## Minimum table dimensions for this obstruction

Three or fewer records cannot give a noncrown here. With three records,
no column can have singleton support: all other columns would have to meet
it, making that record universal. All columns thus have size two, and all
three pairs must occur to avoid a universal record. Fewer records cannot meet
the intersection and nonuniversality conditions.

Suppose a noncrown row rejects just A and there are at most four observations.
The other rejected sets avoid A, cover the remaining classes and form an
antichain. They cannot be pairwise disjoint, or reduction gives a crown.
Two overlapping incomparable sets on at most three classes must be pairs,
say BC and BD. Column intersection for A and B requires a rejected set
avoiding both. Only CD is possible by the antichain condition. Now every pair
of classes outside A occurs in a rejected set. No N edge is possible outside
A, and none is possible inside A. This gives a bipartite graph, which forces
a crown by the [classification](profile_copies.md). Thus four records and
five observations are minimal for the noncrown one-class obstruction.

**Follow-up:** The [parity family](profile_parity.md) rules out every
constant bound on sites per class. A computable bound in terms of the
reduced table remains open.
