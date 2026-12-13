# Total sites in the parity family

**Question:** Does unbounded observation multiplicity force more than a
constant times the number q of observations in the parity examples?

**Answer:** No. For every odd m >= 3 let L = 2^(m-1) and q = L+2m. The
[parity table](profile_parity.md) has a realization on 3L-2 sites. This is
less than 3q, including for composite m. It is the minimum among realizations
in which every two maximum independent sets intersect. The minimum without
that condition is between 2L and 3L-2. These bounds concern the specified
family, not all incidence tables.

Use the [reconstruction setting](profile_reconstruction.md) with free Y order.
Write B_* for the rejected set of all L string classes X_s. For each even
string s of length m, B_s rejects X_s and the m position classes P_(i,s_i).
A lift includes all sites of the indicated classes. The parity proof excludes
the transpose and gives n >= 2h >= 2L, where h is the independence number.

## 1. Change weights between positions

Use one site for each X_s. Divide L-1 by m with quotient b and remainder e.
Give each of the two classes at position i the same size b_i. Set b_i = b+1
at e positions and b_i = b elsewhere. Thus sum b_i = L-1. Use the original
contacts: join opposite values of each position and join X_s to each position
value that disagrees with s. Keep all such edges and no others. The graph is
triangle-free. The lifts of B_* and every B_s have size L.

An independent set using some but not all positions leaves j free positions,
1 <= j <= m-1. It contains at most 2^(j-1) string sites and at most
L-1 minus the sum of the j omitted weights in position sites. We claim

    j b >= 2^(j-1).

The ratio 2^(j-1)/j is nondecreasing, so it suffices to test j = m-1. For
m = 3 this is equality. For m >= 5, b >= L/m - 1, and (m-2)L >= 2m(m-1)
(the inequality holds at 5 and the left side grows faster at each step).
Thus (m-1)b >= L/2. This proves the claim. Partial choices have size at most
L-1. All positions with odd parity also give at most L-1. With no positions
or all positions of even parity, equality at L requires the entire lift.

The maximum sets are therefore exactly the specified lifts. They intersect
pairwise. The [complete core argument](profile_parity.md) uses only these
sets and the contacts, not equal sizes across positions. It still gives one
core per choice of one site in each class of a rejected set. There are
1 + L times the product of the b_i (that is, `1 + L * prod(b_i)`) cores.
The rule is [L+1,3]. The construction uses

    n = L + 2 sum b_i = 3L-2,     largest class = ceil((L-1)/m).

## 2. A matching lower bound if maximum sets intersect pairwise

This additional hypothesis is about the original graph, **not** row or
column intersection. It does not assume complete contacts between classes.

Any independent set meeting all maximum sets contains a core, and thus lies
in its lifted rejected set: it has no neighbour in that core. If every two
maximum sets intersect, each maximum set meets all the others. By maximality
it equals a lifted rejected set. The converse need not be assumed. Call a
string missing if its rejected set does not lift to a maximum set.

### Missing strings cannot differ in just two positions

Suppose s,t are such a pair. Fix the m-2 positions where they agree to the
**opposite** values. Take the lifts of those m-2 position classes and both
string classes extending these fixed values with even parity. The union T is
independent. Indeed each position pair is compatible with either extension,
and the two string classes occur together in B_*. No lifted rejected set
contains T: it includes position sites and two distinct string classes.
Consequently T misses some maximum set. It meets the special lift and meets
all string lifts other than those for s and t. Hence at least one of these
two lifts must be maximum.

Flipping any one bit of a missing string gives m odd strings. Two missing
strings cannot share such an odd neighbour. Thus at most L/m strings are
missing.

### Four maximum sets count the position sites twice

For m >= 5, start with four strings whose first three bits are 000, 011,
101, 110. Repeat the first bit in the remaining m-3 positions. All four are
even, and each position has two zeros and two ones. Add the same even string
to all four by bitwise exclusive OR. Among the L choices of this shift, at
most 4L/m < L choices put a missing string into the four. Some shift therefore
gives four maximum lifts with each bit value used twice per position.

Let x be the number of string sites and p the number of position sites. The
special lift is independent, so h >= x >= L. Summing the sizes of the four
maximum lifts counts each position site twice. It counts four distinct string
classes once each. These four contain at most x-(L-4) sites. Therefore

    4x <= 4h <= 2p + x - L + 4,
    p >= (3x + L - 4)/2 >= 2L-2.

This gives n >= 3L-2 and largest class >= ceil((L-1)/m). For m = 3 the ten
nonempty classes alone give the result. Section 1 attains both minima. A
smaller realization in either measure must have two disjoint maximum sets.

## 3. A finite test in the intersecting-maximum case

More generally, fix an orientation and suppose its permitted graph P is
triangle-free. If all maximum sets intersect pairwise, a realization can use
**all** permitted contacts between classes. To see this, add all such edges
to a witness. No triangle appears because P is triangle-free. Each maximum
set is a lifted rejected set, so no maximum set is lost. Adding edges cannot
create new ones. Each old core is also inside its own lift, so is still
independent. The maximum family has not changed; independence can only be
lost, and every surviving transversal contains an old core. Thus precisely
the old cores remain. Their neighbourhoods cannot grow inside their own
lifts and already cover the outside. This proves the assertion.

This gives a terminating test with free Y order for this restricted problem:

1. Enumerate nonempty pairwise intersecting subfamilies F of the rejected
   sets as candidates for the maximum sets on classes.
2. Find positive class weights w. Require each weight >= 1. Require equal
   total weight on all members of F. Require every other independent set of
   P to weigh at least one less than a fixed member of F. These are finite
   rational linear constraints. A rational solution scales to an integer one
   by clearing denominators. Scaling preserves every required gap.
3. In P find all inclusion-minimal independent sets meeting every member of
   F. Require their neighbourhoods to give exactly the row supports. In a
   complete expansion a maximum set takes whole classes and a minimal
   transversal takes at most one site per class. Thus this test is exact by
   the reconstruction theorem. It does not depend on which feasible positive
   weights are used.

The parity permitted graph is exactly the graph of section 1 on classes:
any two different positions can be extended to even parity. With all contacts
present, any maximum set must meet every rejected set, since each contains
a core. Its class support must include a string to meet B_*. A partial choice
of position values misses the string lift with all those values reversed
and parity completed on a free position. Thus a maximum set can use either
no positions or all of them. Maximality then makes it a prescribed lift.
These lifts all intersect. Consequently a parity realization that improves
on section 1 must also omit some permitted contact.

## 4. Verification and limits

Run `python -B check_profile_total.py` and `python -B check_profile_parity.py`.
[The total checker](check_profile_total.py) checks every distance-two pair
and the balanced four-string shift count for m = 5, 7, 9. It uses the
[parity checker](check_profile_parity.py) to build the individual sites,
verify their identical neighbourhoods within each class and complete contacts
between adjacent classes, then enumerate maximal independent sets on classes
and restore their full sizes. Core counts use products, not explicit lists.

| m | q | Old construction | New sites | Largest new class | Maximum sets |
|---:|---:|---:|---:|---:|---:|
| 5 | 26 | 46 | 46 | 3 | 17 |
| 7 | 78 | 190 | 190 | 9 | 65 |
| 9 | 274 | 2298 | 766 | 29 | 257 |

The general proofs are mathematical, not Agda formalizations. The finite
linear test is a criterion, not an implemented solver.

**Unanswered:** Can disjoint maximum sets reduce the parity minimum? Is there
a constant C with n_min <= Cq for all realizable tables? The conditional
optimum tends to 3q in ratio, but is not an unrestricted lower bound.
