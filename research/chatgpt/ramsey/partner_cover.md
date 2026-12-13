# Update higher grades with opposite-color covers

**Question:** Must we assign each excess contact to a row?
**Answer:** No. Choose maximal opposite-color covers. Intersect their
constraints on one common set. This removes the individual contact choices,
not the choice of covers. The result is an exposure table, not a list of
all legal row assignments.

## Exact projection

Use the two-color [set update](partner_sets.md) after a legal addition.
Let V include the new site. Fix the target color c, the opposite color d,
and grade t. Write B_j = B(c,j) for the transferred upper bounds. First
calculate both exact singleton tables by the previous grade-one formula.
For each member C of M'(d,1) form the **core** K = V minus C. These are
minimal legal c-neighborhoods of individual rows, not the maximal ones.

We seek a legal c-block of t rows whose common c-neighborhood contains D.
Choose t cores K_i, with repetition allowed. For each nonempty group J of
row positions write K_J for their intersection. Then D is exposed exactly
when some choice of cores satisfies

    for every J, some A in B_|J| contains both K_J and D.          (1)

**Necessity.** Given legal rows R_i in color c, enlarge each complementary
neighborhood to an exact opposite-color maximum C_i. Then K_i is contained
in R_i. Each actual group intersection contains K_J and D. The upper bound
for that group therefore covers both.

**Sufficiency.** Use the canonical rows R_i = K_i union D. Each complement
is C_i minus D and passes the opposite-color upper test. Every group
intersection equals K_J union D, so (1) gives all target-color tests.
No other test is needed. Arbitrarily shrinking a legal opposite neighborhood
need not give a legal row by itself: the singleton groups in (1) matter.

The witness can expose more than D. If D is maximal it exposes exactly D.
For grade two the pair condition is V minus A contained in C_1 union C_2,
with D contained in A. Both singleton conditions must also hold. For larger
grades impose the cover condition on **every** group, not just the full one.

## Calculate all D at once

For fixed cores and group J keep the members of B_|J| containing K_J.
Start with the family {V}. For each group take all intersections of one
current member and one retained bound. Remove proper subsets. An empty
family rejects this choice of cores. This computes the maximal D satisfying
(1): intersection combines two subset requirements, and a larger bound can
replace a smaller one in every later intersection. Unite the answers across
choices of cores and retain maximal members. No loop over all D is needed.

**Equivalent minimal-transversal form.** For each grade j let F_j consist
of the minimal sets not covered by B_j. These are the minimal hitting sets
of the complements of its members. For fixed cores form the residual edges

    F minus K_J, for every nonempty J and every F in F_|J|.

Condition (1) says precisely that D contains no residual edge. Thus the
maximal answers are the complements in V of the minimal hitting sets of
these edges. An empty edge rules out this choice. No edges give the single
answer V. This is an alternative calculation, not an extra test required by
the implementation.

## Combine equivalent partial choices

For each j retain only the maximal K_J over groups of size j. A larger K_J
imposes the stronger condition in (1). Call the resulting family H_j. Start
with H_0 = {V} and empty higher levels. On adding a core K, use the **old**
levels on the right:

    H'_j = Max(H_j union {A intersect K : A in H_(j-1)}), j >= 1.

A group either omits or uses the new position. Intersection preserves
inclusion, so discarded members cannot become necessary later. Equal lists
of levels at the same depth can be merged. A list with no answer cannot
acquire one by adding a row. This avoids storing ordered tuples and assigning
excess labels to positions. The number of distinct lists and maximal sets
can still be exponential. No general speed advantage is claimed.

## Example [3,4]

Use the all-N addition p in [the previous example](partner_sets.md). For
N-linked pairs the maximal opposite Y neighborhoods are ap, bp, zp. The
cores are bz, az, ab. Every two cores intersect among a,b,z. The candidate
bound {p} contains no such intersection. No other pair bound contains p,
so no permitted pair can expose p. Repeating bz or az realizes each of the
two actual maxima. The calculation needs no choice about which row loses
which excess contact.

## Scope

[PartnerCover.agda](PartnerCover.agda) proves projection and realization
for abstract cores and group bounds, with decidable membership in D for
realization. The graph interpretation, finite maximal families, profile
recurrence and hitting-set formula are mathematical deductions.
[check_partner_cover.py](check_partner_cover.py) implements the intersection
and profile calculation, not transversal enumeration. Its independent graph
tests cover 328 proposals with reference restrictions under [3,4], eight
under [4,4] and eight under [3,5] without extra reference restrictions.
A further test requires reuse of the only available cover at grade three.

**Follow-up:** [Profile futures](profile_future.md) gives the exact merge
criterion and a direct update by subtraction of one core occurrence.
