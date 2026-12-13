# Disjoint maximum sets in parity realizations

**Question:** Can two maximum independent sets be disjoint in a realization
of the [parity table](profile_parity.md)?

**Answer:** Not if all sites in each observation class have identical N
neighbours. This includes graphs that omit permitted contacts. The result
also holds if only the position classes have identical neighbours within
each class and opposite values at every position have complete contact.
The unrestricted question remains open.

Use the [same reconstruction hypotheses](profile_total.md). A class is a
twin class if all its sites have the same N neighbours. A maximum independent
set takes all or none of each twin class. Write X for all string sites.
Use B_* = X and B_s = X_s together with all P_(i,s_i) for the **site** sets.
A maximum set must meet every B because each contains a compulsory core.
Each B is independent and dominates every site outside it. Only opposite
position values or a string and a disagreeing bit can have N contacts.

## 1. Restrictions when each position class is a twin class

Each string site x in X_s has neighbours at all but at most one position.
Otherwise flip two positions with no neighbours to obtain an even string t.
Then x is outside B_t and has no neighbour in it. This contradicts domination.
Say x skips i if it has no neighbour at i. At every other position it has
contact with **all** sites of the bit opposite to s, by the twin hypothesis.

Let M be a maximum independent set. It contains a string site since it meets
B_*. Suppose first that M uses at most one bit value per position.

* If M uses no positions, maximality gives M = X.
* If M uses k positions with 2 <= k < m, choose an even string t opposite
  at those positions. M must meet B_t in X_t. Such a site would skip at
  least two positions. This is impossible.
* If M uses all positions with odd parity, the complementary string is even.
  The same argument excludes M. With even parity s, every different even
  string disagrees at least twice. Thus only X_s is possible and M = B_s.
* If M uses only position i with value v, it contains the whole class P_(i,v).
  It contains every string site with bit v at i, by maximality. For each
  string t with the other bit it must contain at least one site of X_t to
  meet B_t. Such a site skips i. In particular M meets **every** string class.

If M uses both bits at j, then the two position classes at j have no contact.
Each string site in M skips j. Thus M cannot use both bits at a second
position. Also each X_s must contain a site that does **not** skip j: this
is the only way B_s can dominate P_(j,1-s_j) when the opposite pair has no
contact. In particular any string class represented in M has distinct
neighbourhoods within the class.

## 2. Exclude disjoint pairs in two cases

When all classes are twin classes, the last case is impossible. The case of
one position is also impossible: M meets every string class, so it contains
all of X. But X dominates every position site. Thus every maximum set is a
prescribed B. The B sets intersect pairwise.

If only position classes are twin classes but every opposite pair has complete
contact, the last case is again impossible. A maximum using just one position
would meet X, all B_s, and all other one-position maxima: for the latter,
it contains an entire string class and each of the others meets that class.
It would therefore meet every maximum set. Any such maximum set contains a
core and must equal its lifted rejected set by maximality. No B uses just
one position. This excludes the one-position case as well.

In both cases the [conditional minima](profile_total.md) now apply without
assuming intersection separately: n_min = 3L-2 and mu_min = ceil((L-1)/m).
The balanced construction belongs to both cases.

## 3. A necessary condition for a smaller realization

Assume only position twins. Any improvement on either minimum requires two
disjoint maxima by the conditional minima theorem. A disjoint pair must
include a maximum using both values at some position j.
Indeed X and every B_s meet all maxima, and two one-position maxima meet.
If its partner uses just one position i with value v, then i differs from j.
Every string site in the doubled maximum has bit 1-v at i, because the
partner takes all string sites with bit v. The doubled maximum takes all of
P_(i,1-v) by maximality. Each string class it uses has one copy skipping j
and a different copy skipping i in the partner. Thus a search with position
twins must allow both an absent opposite pair and a split string class.

## 4. Why a single deletion fails

In the balanced construction for odd m >= 5 remove the contacts from the
zero string to the opposite bit at one position. The unit vector at that
position and the zero string site now form an independent set of size L
when each chosen position class is taken in full. It is maximum: a partial
choice gains at most one string site over the old bound L-1, and a full
choice can gain only for this odd vector. This maximum misses the whole B
of the complementary even string. That row cannot have a core. The new graph
is not a realization, even though it has the desired disjoint pair.

[check_profile_disjoint.py](check_profile_disjoint.py) checks the deletion
for m = 5, 7, 9 on weighted twin classes. For m = 3 it enumerates all 32768
subgraphs of the permitted graph on classes. Of these, 332 make each B
maximal independent. In all 332, each maximal independent set that meets
every B is itself a B. These are necessary tests, not claims that all 332
admit weights or realize the table.

**Follow-up:** [Minimum total with position twins](profile_position_twins.md)
excludes any reduction in total size when only string classes can split, even
with absent opposite pairs. Existence of disjoint maxima at larger sizes and
the minimum with split position classes remain open.
