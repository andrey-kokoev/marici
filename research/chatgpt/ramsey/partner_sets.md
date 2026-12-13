# Update by operations on maximal sets

**Question:** Must the [direct update](partner_update.md) list all possible
contact rows? **Answer:** No. Calculate upper bounds by intersection. For
one row, filter those bounds directly. For larger blocks, split a candidate
only where its common contacts exceed a bound. This can still cost exponential
time. The method does not assume that maximal rows can be combined unchanged.

## Transfer each bound through the new site

Use two colors, prohibited orders r_c >= 3 and the restricted clique tests
of the direct update. Fix one current partner. Use L for the old labels,
p for the new site, P_c for its c-neighbors in L, and V = L union {p}.
Write M_j for the old maximal neighborhoods in color c. A family covers D
if one member contains D. Reject p unless M_1 covers P_c for both colors.
The restricted tables include reference-parent legality, as explained in
[the decoder](partner_update.md). No additional external restrictions apply.

Set M_(r_c-1) = {empty set}, not the empty family. For 1 <= j <= r_c-2 form

    B(c,j) = Max( M_j union
      { {p} union (A intersect ((L minus P_c) union H))
        : A in M_j, H in M_(j+1) } ).

Here Max removes proper subsets. To prove the formula, let D be the common
c-neighborhood in V of j new sites joined in c. Without p in D the old
test needs only M_j to cover D. With p in D the j sites still require
M_j to cover D minus p. The block with p added also requires M_(j+1)
to cover D intersect P_c. At the last grade this intersection must be
empty. Solving these two inclusions gives the second term. This formula
handles just this subset and color, not the entire legality test.

## One row: no split

Let d be the other color. A c-neighborhood R is possible exactly when
B(c,1) covers R and B(d,1) covers V minus R. Increasing R makes the second
condition easier. Thus the exact first grade is

    M'(c,1) = { A in B(c,1) : B(d,1) covers V minus A }.

No smaller subset of a rejected maximum can pass the opposite-color test.
No search over rows is needed.

## Several rows: split only the excess

For a c-block of size t let R_i be the c-neighborhood in V of row i.
Order tuples by componentwise inclusion. For each nonempty set J of row
indices require

    B(c,|J|) covers the intersection of R_i over i in J.           (1)

For each i also require

    B(d,1) covers V minus R_i.                                    (2)

These are all the decoder tests. No two block sites join in d, so the
opposite color needs only singletons. Tests involving p alone already passed.

Start with one tuple with every component V. Impose (1) in increasing order
of |J|. If the current intersection is covered, keep the tuple. Otherwise,
for each bound A in B(c,|J|), form the excess

    E = (intersection of R_i over i in J) minus A.

For each label in E remove it from **one** component in J. Take the union
over these choices and over A. An empty family of bounds gives no result.
Keep only maximal tuples after each constraint. Discard a tuple as soon as
it fails (2), including during a split. Finally intersect the components of
each remaining tuple and keep the maximal intersections. This gives M'(c,t).

**Proof.** Deletions preserve earlier conditions (1). Any feasible smaller
tuple uses some bound A and omits each excess label in at least one component
of J. Choose one such component for each label. The resulting split tuple
contains the feasible tuple. Condition (2) passes to larger tuples, so early
rejection cannot lose a solution. Removal of a dominated tuple preserves
an upper representative for every feasible tuple. At the end each surviving
tuple is legal. Component intersection preserves inclusion, so the maximal
outputs are exact. The method can generate |J|^|E| choices for one bound;
it avoids a mandatory enumeration of all rows, not all large searches.

## A bound is not always attainable

Use the [3,4] example in [partner_update.md](partner_update.md): old sites
a,b,z with ab=N on G, ab=Y on H, az=bz=Y and p all N. For N-linked pairs,
B(N,2) consists of az, bz and the singleton p. The actual maxima are az and
bz. If both rows join p in N, neither can also share another N-neighbor:
together with p that would give an N four-clique. Each row can have at most
one Y contact among a,b,z (az,bz are Y on G and ab is Y on H). Thus each
has at least two N contacts there and the two sets intersect. The bound p
is impossible. This is why the upper-bound formula alone is not the update.

## Verification

[PartnerSets.agda](PartnerSets.agda) proves preservation of upper
representatives by a split with specified safety and coverage, dominance
pruning, upward filtering and monotone queries. The transfer formula and
concrete excess split are mathematical proofs above. The implementation
[check_partner_sets.py](check_partner_sets.py) compares all child entries
with direct graph tests. Only the verification code lists all proposal rows.
The measurement counts the largest individual split batch or combined family
before dominance pruning. It is not a bound on total work or memory.

**Follow-up:** [Opposite-color covers](partner_cover.md) eliminate the
choices for individual excess labels and give a minimal-transversal formula.
