# Minimum total with identical neighbours inside each position class

**Question:** Can different string copies reduce the total in the parity
family if sites within each position class have identical N neighbours?

**Answer:** No. For odd m >= 3, set L = 2^(m-1). The exact minimum under
this condition is 3L-2. No assumption on intersections of maximum independent
sets is needed. Opposite position classes need not have contact. For m >= 5,
a realization in this case with disjoint maxima needs at least 3L sites.

Use the [parity table and the original reconstruction conditions](profile_parity.md).
The transpose is impossible. Write X for all x string sites, p for the number
of position sites, h for the independence number, and n = x+p. We have
n >= 2h >= 2x and x >= L. The [balanced construction](profile_total.md)
uses 3L-2 sites. For m = 3 the ten nonempty classes suffice for the lower
bound. Assume m >= 5. If all maximum sets intersect pairwise, the earlier
[conditional minimum](profile_total.md) applies. Assume a disjoint pair.

## 1. What the position classes imply

Use B_s for the sites of the string class X_s and all position classes
P_(i,s_i). The special rejected set is X. Each rejected set is independent
and contains a core, so it meets every maximum set. An independent set in
no rejected set misses some maximum set: otherwise it contains a core and
lies in that core's rejected set.

Call a position **joined** if its two values have complete N contact and
**open** if they have none. These are the only cases under the hypothesis.
Let c and d be their counts, with c+d=m. No contact joins different positions.
A string site skips i if it has no neighbour at i. Each skips at most one
position: otherwise flipping two skipped bits gives another even string whose
rejected set cannot dominate the site.

By the [maximum-set classification](profile_disjoint.md), a maximum set is:

* X or a B_s;
* a set using just one position i with a single value v. It contains every
  site in every string class with bit v there. For each string with the other
  bit it contains at least one site skipping i. Write N_(i,v) for this case;
* a set using both values at an open position j. All its string sites skip j.

A maximum takes whole position classes. Two one-position maxima meet because
each meets every string class and contains some entire string class. Thus a
disjoint pair requires a maximum using both values at some j. In particular
d >= 1. Choose a string site in it, of class X_s. This site skips j.

**There must also be a one-position maximum.** Take this site, all position
classes for s, and the other value at j. This set is independent and lies in
no rejected set. A maximum disjoint from it avoids X as a candidate, cannot
use both values anywhere, and cannot be a B_t: t agrees with s somewhere
because two even strings of odd length cannot be complements. Hence the
maximum is N_(i,v), with i different from j and v opposite to s_i.

## 2. Two or more open positions

Each maximum B_t requires at least d sites in X_t. Indeed the position
part of B_t can be enlarged by adding the opposite values at all open
positions after removing X_t. The resulting independent set has size at
least h - |X_t| + d and at most h.

We show that x >= 3L/2. This gives n >= 3L.

**If c >= 2:** Fix two joined positions. Pair even strings by flipping these
two bits. In each pair s,t at least one B is maximum. To see this, fix all
other positions to the opposite of the common bits of s,t. Take the selected
position classes and the two whole string classes that extend these fixed
values with even parity. This independent set lies in no rejected set. It
meets X and every one-position maximum through a whole string class. It
meets each maximum with both values at an open position, because every open
position is fixed. Only B_s and B_t can miss it. Thus at least L/2 string
classes have size at least d >= 2. The other classes are nonempty.

**If a one-position maximum N_(i,v) uses an open position:** For every t
with t_i different from v, X_t has a site skipping i. It also has a site
not skipping i, since B_t must dominate the opposite position class at i
and there is no contact between the two values. This again gives at least
L/2 classes of size at least two.

**Remaining case:** There is exactly one joined position i, and all
one-position maxima use i. Fix one such N_(i,v). For each s with s_i not
v take a site in X_s skipping i. Add the position classes of the odd string
r obtained by flipping i in s. This set is independent and in no rejected
set. It meets X and every maximum using both values at any position. It
meets N_(i,v) at the chosen position value. If N_(i,1-v) exists it contains
the chosen string site. The only maximum left that can miss this set is
B_t for t the complement of r. Distinct s give distinct t. Thus at least
L/2 string classes have size at least d, as required.

## 3. Exactly one open position

Call t missing if B_t is not maximum. Here c = m-1 >= 4. The pair argument
in section 2 works for **every** pair of joined positions. Thus the c odd
strings obtained by flipping one joined bit of a missing string cannot also
arise from another missing string. There are at most L/c missing strings.

We can choose four nonmissing even strings with two ones at every position.
Start with any four balanced even strings, for example the four even triples
with the first bit repeated in the remaining m-3 positions. Translate all
four by the same even string using exclusive OR. At most 4L/c of the L shifts
can put a missing string in the four. This suffices unless c=4 and exactly
L/4 strings are missing.

In that boundary case start with two distinct missing strings u,v. Complete
them to a balanced four as follows. At positions of agreement set both new
bits opposite to u. At positions of disagreement set the two new bits to
opposite values. At least two positions differ, so choose these values to
make the first new string even. The second is then even too, since the four
have even column sums. At least one position agrees, so the four strings
are distinct. The zero shift now hits two missing strings. The L incidences
of shifts with missing entries therefore occupy fewer than L shifts. A
shift with no missing entry exists.

The four corresponding maximum sets count each position site twice and
count four string classes once. The remaining L-4 string classes are nonempty.
Consequently

    4x <= 4h <= 2p + x - L + 4,
    n = x+p >= (5x + L - 4)/2.

The string site skipping the open position j from section 1 needs a second
site in its class to dominate the opposite value at j. Hence x >= L+1 and
integrality gives n >= 3L+1.

## 4. Scope and checks

In all cases a disjoint pair costs more than 3L-2 for m >= 5. This proves
the total minimum, not impossibility of disjoint pairs at larger totals.
Any smaller unrestricted realization must split the neighbourhoods inside
at least one **position** class. For m >= 5 an optimum with position twins
also has x=L by the four-set inequality in the intersecting case, so each
string class is a singleton.

Run [check_profile_position_twins.py](check_profile_position_twins.py) for
finite checks of the counting arguments. These checks do not enumerate
arbitrary site graphs. The proof is mathematical, not an Agda formalization.

**Unanswered:** Can nonidentical sites in a position class reduce the total?
