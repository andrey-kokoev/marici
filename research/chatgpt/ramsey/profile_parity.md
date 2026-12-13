# No constant bounds the number of sites per observation

**Question:** Can every realizable table use at most three sites per observation,
or at most some other fixed number?

**Answer:** No. For every odd m >= 3, put L = 2^(m-1). We construct a table
with L+1 records and q = L+2m observations. If mu is the minimum possible
largest observation class, then

    ceil(L/(2m)) <= mu <= (L-1)/gcd(m,L-1).

The lower bound tends to infinity. It holds even when the Y order and the
coordinate cut can change. For m = 7 the table requires at least five sites
in some class. The construction uses at most nine. The [balanced construction](profile_total.md)
improves the upper bound to ceil((L-1)/m) for every odd m and uses 3L-2 sites.

Use the [reconstruction hypotheses](profile_reconstruction.md): ordinary
active [h+1,3], complete initial cores, grade one, pairwise intersections on
both sides, no universal row or column, no extra filters. Only the reduced
incidence table is prescribed. A rejected set is the complement of a row.

## 1. A lower bound from one row

In this setting every rejected set on original sites is independent. Also,
no site belongs to every maximum independent set. To recall why, such a site
v would be a singleton core. Its neighbours form an independent set by
triangle exclusion and meet every edge by reconstruction. Thus their
complement is independent. A maximum set containing v must be precisely this
complement, so it is unique. Every site in it is now a singleton core. Since
there are no isolated sites, coverage of every edge forces each of these
cores to have the entire opposite side as its neighbourhood. This would give
universal columns.

Here is the union-intersection inequality for maximum independent sets
(the independent-set form of Hajnal's lemma). Let U and I be the union and
intersection of any nonempty family of maximum sets of size h. Then

    |U| + |I| >= 2h.

Start with one set. On adding another maximum set M, the sites lost from I
are I minus M. They are independent and have no edges to M intersect U:
every site of U lies in a previous set containing all of I. Thus

    |I minus M| + |M intersect U| <= h,

so the loss from I is at most the gain |M minus U| in U. Apply the inequality
to all maximum sets. Their intersection is empty, so n >= 2h.

If a row rejects r of the q classes, let B be the sites of those r classes.
Then r <= |B| <= h. Thus at least |B| sites lie outside B, in just q-r
classes. In the tested orientation this proves

    largest class size >= ceil(r/(q-r)).

This bound needs no knowledge of the graph or the original class sizes.
For a free cut, also check the transpose.

## 2. The table

Let E be the L binary strings of length m with an even number of ones. Use
one observation X_s for each s in E and two observations P_i,0 and P_i,1 for
each position i. Write X for the set of all X_s. Specify the zeros of the
table, not its ones. The rejected sets are

    B_* = X,
    B_s = {X_s} union {P_i,s_i : 1 <= i <= m}     for s in E.

All rows are distinct. Each X_s is rejected by the special row and its own
string row. Each position observation is rejected by exactly the string rows
with that bit value. These supports are distinct: any two positions can be
set independently, with a third position available to fix parity. No row or
column is empty or universal.

The special row and a string row both accept the opposite bit at each
position. Two string rows accept some third string observation. Two position
observations are both accepted by the special row. Two string observations
are accepted by a third string row. For a string observation and a position
observation, choose a different string with the opposite bit at that position;
there are L/2 >= 2 choices before excluding the given string.

**The orientation is forced.** Every two rejected sets intersect. The special
set meets B_s at X_s. Two even strings agree at some position, since the
complement of an even string of odd length is odd. Therefore no two original
row supports cover all observations. The transposed permitted graph has no
edges, so it cannot realize this table. Apply section 1 to the special row:
r = L and q-r = 2m. This proves the stated lower bound in every realization.

## 3. Contacts and the maximum independent sets

Set g = gcd(m,L-1), a = m/g and b = (L-1)/g. Give each X_s exactly a sites
and each P_i,v exactly b sites. Join all pairs between the following classes
by N contacts:

* P_i,0 and P_i,1 at each position i;
* X_s and P_i,1-s_i at each position i for each s.

Use Y for all other pairs. There are no N edges within a class. The position
sites alone form disjoint complete bipartite graphs. A string site has an
independent neighbourhood and there are no edges between string sites. Thus
there is no N triangle.

Write lift(B) for all sites of the classes in B. The claimed maximum sets are
exactly the lifts of the displayed rejected sets. Each has size

    h = aL = a + mb.

Indeed an independent set using position sites at k positions chooses at
most one bit per used position. For 0 <= k < m there are exactly L/2^k even
extensions of these choices. Hence the size is at most

    f(k) = kb + aL/2^k.

At k = 0 this is h. At k = m-1 it is (m-1)b + a < h. The function is convex
on this interval, so all integer values for 0 < k < m are strictly below h.
At k = m an odd string gives at most mb < h, and an even string gives at
most mb+a = h. Equality requires all compatible sites. This proves the claim
and gives the active rule [h+1,3].

## 4. All compulsory cores, not just selected cores

An independent transversal must meet every maximum set. In particular it must
contain a string site to meet lift(B_*).

* With no position sites, it must contain a site of every X_s to meet each
  lift(B_s). Minimality requires exactly one per class of B_*.
* With 0 < k < m positions, choose an even string t opposite to every chosen
  bit, using a free position to fix parity. The transversal cannot contain
  X_t sites because they are adjacent to the chosen position sites. It also
  misses all position classes of B_t. Thus it misses lift(B_t), a contradiction.
* With all m positions, compatibility with a string site forces an even string
  s. The transversal lies in lift(B_s). It needs X_s to meet lift(B_*).
  For each i, flip every bit of s except i. This flips m-1 bits, an even
  number. The new string's rejected set meets B_s only at P_i,s_i. Thus the
  transversal needs every one of these position classes. One site from each
  class of B_s suffices because the rejected sets intersect pairwise.

These are all cores. Sites of a class have identical neighbours. Choosing
one per class of a maximum set therefore gives the same neighbourhood as the
whole set, namely its complement by maximality. No edge lies inside a rejected
set, so no two-site minimal demand remains. Reading the counts and leaving
all demand bits unread gives exactly the prescribed table. The complete core
count is a^L + L a b^m. The construction uses aL + 2mb original sites and
its largest class has size b, since L-1 >= m.

## 5. Checks and consequences

[check_profile_parity.py](check_profile_parity.py) builds the unweighted
contact graph on individual sites. It enumerates maximal independent sets
by a pivot search on the complement. It checks that the only maximal sets
meeting every maximum set are the claimed maximum sets. For each of these it
checks necessity of each class by a maximum set meeting it only there, and
checks equality of neighbourhoods inside classes. It counts the choices of
representatives by multiplication, not by listing hundreds of millions of
cores. For m = 3 it also checks explicit minimal words.

| m | Sites | h | Maximal sets | Maximum sets | Cores | Table | Bounds on mu |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 10 | 4 | 15 | 5 | 5 | 5 x 10 | 1 to 1 |
| 5 | 46 | 16 | 163 | 17 | 3889 | 17 x 26 | 2 to 3 |
| 7 | 190 | 64 | 1739 | 65 | 306110017 | 65 x 78 | 5 to 9 |

Run `python -B check_profile_parity.py`. These checks support the general
mathematical proof; they are not an Agda formalization.

For any requested k, choose an odd m with 2^(m-1) > 2m(k-1). The resulting
table forces mu >= k. In terms of q, this family gives a worst-case lower
bound of order q/log(q) on the largest class. This does **not** imply that
the minimum total number of sites divided by q is unbounded. For example,
for odd prime m, Fermat's little theorem gives a = 1 and the displayed
construction uses just 3L-2 sites.

**Follow-up:** [Total sites in the parity family](profile_total.md) proves
optimality of the balanced construction when all maximum independent sets
intersect pairwise. For m = 7 this gives nine sites in the largest class
under that extra hypothesis. The unrestricted minimum remains open.
