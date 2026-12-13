# A linear size bound for each contact limit

**Question:** For each fixed d, is a linear number of sites per part
sufficient to expose every internal contact that admits both colors?

**Answer:** Yes. Use [b,b] and at least two parts. Fix one color c. Each
site has at most d contacts of color c to each other part. Do not limit
contacts inside a part. For integer d >= 1 the following conditions suffice:

    b >= 16d²,     each part has at least 3d² b sites.

The observer needs only undirected toggles of old pairs. The coefficient
3d² is sufficient, not an optimum. The proof also permits d to vary within
the displayed range. Section 5 gives a constant for all b at fixed d.

## 1. The number of parts

Write e for the other color and m for the number of parts. Compare legal
states G and H that differ only at p = uv in part A. The color of p is e
in G and c in H. Keep the order, labels, marks and rule fixed. We use the
[observation rule](profile_toggle.md). The observer can calculate the test
from the two hypotheses. No step requests a direction or reads a color.

If m >= b, choose one site from each of b parts to form an e clique. At
step t+1 the t sites already selected exclude at most dt sites of the next
part. Since 3d² b > d(b-1), a choice always exists. This contradicts
legality. If md < b, [the two-part test](profile_bounded_degree.md),
section 1, exposes p: here b >= 2d+2 and every other part has at least b-2
sites. Thus it remains to treat

    b/d <= m <= b-1.

The proof below uses only changes from e to c on pairs other than p.
Such changes cannot create an e violation.

## 2. Count pairs with many common neighbors

Call a pair risky if it has at least b/2 common c neighbors outside the
part or parts of its endpoints. For a pair inside one part exclude only
that part. These tests depend only on contacts between parts. In particular
they agree in G and H. Evaluate them before the experiment.

For a fixed site x and any target part P, at most

    q = floor(2md² / b)

sites y in P other than x form a risky pair with x. Count paths x,z,y of
color c with z outside the parts of x and y. There are at most md choices
for z, then at most d choices for y in P. Each risky pair uses at least
b/2 paths. This count applies whether or not x belongs to P.

Set r = max(d+1, 2q). We will use parts A and B and r more distinct parts.
The following estimates give enough parts and sites:

- q <= 2d² and r <= 4d² <= b/4.
- 2q <= 4md²/b <= m/4. Also m >= b/d >= 16d, so d+1 <= m/4.
  Thus r <= m/4 and r+2 <= m.
- b >= 2(r+3d+1), since 2(4d²+3d+1) <= 16d² for d >= 1.

## 3. Prepare the sites

**A clique in B.** Choose a part B other than A. Select b-2 sites in B
with no risky pair among them. After t choices at most (q+1)t sites are
excluded, including those already selected. This is less than 3d² b for
t <= b-3 because q+1 <= 3d².

Try to give color c to all pairs of these sites. At the first refusal a
prohibited c clique would contain the refused pair. It cannot meet another
part: a site there would limit its portion in B to d sites. At least b-d
sites outside B would then be original common c neighbors of the refused
pair, which is not risky. Hence the obstruction lies wholly in B. Both
states give the same answer. The b-2 common neighbors in that obstruction
already form a c clique before the refusal. Use them instead. If there is
no refusal, use the selected sites. Either way B now contains a c clique
of order b-2. This reasoning does not assume that all internal changes
succeed. The observer can calculate an obstruction from the common data
in B. No report of the reason for refusal is necessary.

Discard from consideration the members of this clique that form a risky
pair with u or v. At most 2q <= r members are lost. Choose a subset Q of
exactly b-2-r remaining sites. This is only a selection. No site is deleted.
Pairs within Q need not pass the risk test: they are already c.

**One site from each of r other parts.** Start with T = {u,v} union Q.
Choose r further sites, one in each of r distinct parts other than A and B.
Call these sites the set P. At each choice require the following:

1. The new site forms no risky pair with any site already selected.
2. Its c neighbors in B are disjoint from the c neighbors in B of every
   previously chosen member of P.

The first condition excludes at most q(b-1) sites in the next part. For
the second, each previous member has at most d neighbors in B and each
such neighbor excludes at most d sites of the next part. Thus fewer than

    2d² b + r d² <= (2 + 1/4)d² b < 3d² b

sites are excluded in total. The first condition uses the original risk
test. Internal changes in B did not affect it. The second condition ensures
that each site in B has original c contacts to at most one member of P.

## 4. Complete the test

Put W = T union P. This set has b sites. Request toggles to give c to
all pairs in W except p that are not already c. All these changes are
between parts, since Q is a clique and p is left alone. Each changed pair
is not risky. We do not assume that the degree limit survives the changes.

Suppose a prohibited c clique K of order b results in G. It must contain
a pair xy changed in this last stage: the state after preparation was legal.
K cannot lie entirely in W because p is missing. All contacts that meet a
site outside W are unchanged **in this last stage**.

**Case 1: Some site of K outside W is not in B.** That site has at most d
contacts of color c to Q. Hence K uses at most d+r+1 sites of W: at most d
from Q, at most r from P and at most one endpoint of p. At least b-d-r-1
sites of K lie outside W. Of those, at most d are in the part of x because
they see y in c, and at most d are in the part of y because they see x in c.
The two parts differ. Thus at least

    b-3d-r-1 >= b/2

sites outside both parts are original common c neighbors of x and y. Their
contacts to x and y are between parts, so even preparation in B did not
change them. This contradicts the choice of xy.

**Case 2: All sites of K outside W are in B.** At least one such site
exists. It sees at most one member of P in c by condition 2. Thus K has
at most one member of P and at most one endpoint of p. It has at most d
sites outside W: at least one end of xy is outside B and its contacts to
those sites did not change. Consequently

    |K| <= |Q| + 1 + 1 + d = b-r+d < b,

since r >= d+1.

Neither case is possible. G accepts every step, since a c violation at a
prefix would persist to the final proposed state. H must refuse a step:
otherwise W is a prohibited clique. The observer has exposed p.

## 5. A coefficient for all orders and the limit of the result

For fixed d, one can include the finitely many orders 3 <= b < 16d²
without a search. For example, take

    C_d = max(3d², binomial(32d²-2,16d²-1)).

At b >= 16d² the linear proof applies to parts of size at least C_d b.
At smaller b even one such part violates the elementary diagonal Ramsey
bound R(b,b) <= binomial(2b-2,b-1). Thus this last extension is vacuous for
small b. The useful nonvacuous estimate is the explicit 3d² b threshold
for the large orders. Neither bound proves a smallest coefficient.

For an independent family fix all other hidden contacts alike. If a common
construction reaches a state with the stated partition, append the test
to the construction. This proves the same obstruction after construction.
In particular if the minimum part size is n and an internal pair remains
hidden, either b < 16d² or n < 3d² b. Thus any positive integer contact
limit d for that partition satisfies

    d > min(sqrt(b)/4, sqrt(n/(3b))).

If b and n/b both tend to infinity, the required limit also tends to
infinity. This is not a bound on arbitrary additions.

## Recovery

For each accepted toggle, F and R toggle the same pair. R(F(x)) = x and
F(R(y)) = y because the bit changes twice. Refusals are the identity.
Undo accepted steps in reverse order, including preparation. The selection
of subsets does not change the state. For a preceding ordered addition
the source includes the legal row, label and marks. Reading the last row
and removing the added site recovers that source. Appending the recovered
data to the prefix recovers the child. Undo later changes first. No original
site is removed. Both round trips preserve the rule, labels, order and marks.
These are prose proofs, not Agda theorems.

**Unanswered:** Can the size coefficient be reduced? Can independent
concealment and simultaneous additions both grow without bound without
this partition condition? The proof does not exclude a pair between parts.
