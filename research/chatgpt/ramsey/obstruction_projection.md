# Structural and observational obstructions

Fix legal parents G,H on the same labels and a proposal P legal on both.
For I contained in P, keep all specified contacts of its sites. An oriented
test passes on G and fails on H. Use both orientations to test equality.

## Pull back through the prefix

[ObstructionProjection.agda](ObstructionProjection.agda) uses the demands
of [MaskedClique](masked_clique.md). Trace concatenates the prefix and
suffix as it pulls a demand back to the original labels. `sound` and `full`
characterize acceptance. `extract` returns a demand and an actual old clique
from rejection. `match` and `transfer` say that the residual languages agree
iff each obstruction on either side has some obstruction on the other for
the same suffix. The explanations need not agree. Equivalently no suffix
accepted on either side exposes a clique on the other (`necessary`, `reverse`,
`sufficient`). The remaining reductions below are mathematical deductions.

## Local test: old part, reused part, fresh part

For a successful test after I, retain a prohibited c-clique on the failing
side. Split its labels into B (old), J (in I), K (fresh suffix). Then:

* B is a c-clique of H but not G. Only old edges can differ, so |B| >= 2.
* B union J is a c-clique in H+I. The fresh block K has size
  r_c - |B| - |J| > 0 since H+I is legal.
* K is monochromatic in c and joins B union J in c. It must be legal on G+I.

Discard all other suffix sites. This preserves acceptance on G and the
specified violation on H. Conversely these conditions give a distinguishing
suffix. Thus absence of any solution in both orientations is precisely loss.

Use the [exposure criterion](masked_clique.md) with parent G+I and required
set B union J. For each k in K choose a c-neighborhood X_k on the parent,
containing B union J. For every c-clique D (including the empty clique),
require |D| + #{k : D subset X_k} < r_c. Each X_k must meet every opposite
clique of order r_opp - 1. The parent cliques themselves are old cliques
joined to monochromatic subsets of I. This uses only the graded tables and
specified contacts. For a singleton K the required color is the join color.

## One construction for all subsets of P

Use a witness W on the old labels: a new monochromatic block that passes on
G and completes a prohibited clique on H with an old part B. Include every
such choice of old contacts. A template identifies any subset of W with
distinct sites of P, retaining consistent contacts, and assigns all missing
contacts between W and P. Include every such template, in both orientations.
The union G+W+P need not be legal. For each forbidden clique C on this
passing side of the template record its support D = C minus (old union W).
It is a nonempty subset of P minus W. Keep inclusion-minimal supports F_t.

    I preserves the distinction iff some template t has no D in F_t
    contained in I.

Indeed, for a surviving template G+W+I is legal; append just W minus I.
On the other side the witness still rejects. Conversely the local test
above gives W = J union K; identify J with its prefix sites, and complete
any unused cross contacts arbitrarily. Every forbidden clique on the G side
must use a site outside W union I union old, so the template survives.
Identified sites omitted from I can be supplied as fresh sites of W.

Thus the preservation complex is a UNION of ordinary avoidance complexes.
A losing set must contain at least one support from EACH template. Its
minimal members are the inclusion-minimal unions of one chosen support
per template. An empty F_t prevents loss on the whole proposal. If there
are no templates, even the empty proposal does not distinguish the parents.
This is a structural formula, not a compactness or efficiency claim.
For a fixed admitted parent family, intersect preservation complexes over
pairs of different original languages. Further additions with all existing
contacts fixed cannot restore a lost distinction. A different proposal can
change which supports exist.

## Worked obstruction [3,4]

Use the first two parents of [construction memory](construction_memory.md):
G has Y edges 01,13,23; H has 02,13,23. A has Y set {0}, B has Y set {1,2},
and AB is N. The only differing clique parts are pairs 01 and 02 in each
color (neither parent has a monochromatic triangle). For G passing, H failing:

* Y on 02: a fresh z joins 0,2 in Y. This forces N to 1,3 by 01,23, and
  N to A,B by their Y contacts with 0,2. Then {z,3,A,B} is an N four-clique.
  Either addition alone allows this row. Neither site can itself join 02 in Y.
* N on 01: neither A nor B joins 01 in N. Two fresh N-linked sites must both
  join 0,1 in N. At least one must join 2 in Y, since 12 is N on G. That
  site joins 3 and B in N by 23 and B2. Now it forms an N four-clique with
  0,3,B. Without B the two rows with Y sets {2} and {3,A} work (omit A if
  absent). Thus B alone blocks this whole route.

Swapping 1 and 2 gives the reverse direction. The two-site loss is minimal:
blocking the N route does not suffice while the Y route remains.

## Change the proposal, not a later suffix

Choose AB=Y instead. This removes the obstruction on {z,3,A,B}. The first
three parents in the memory example now have distinct row families:
{02,3A}, {01,3A}, {3A}, respectively (each string denotes one Y set).
But parents with Y edges {02,13} and {01,02,13} now merge; AB=N separated
them. Both proposals are legal on all five parents. Thus even on the common
domain the two information kernels are incomparable. Neither choice protects
all these distinctions.

## Why reuse matters

Let H have Y edges 03,04,12 and let G also have 01. Add site 5 with Y set
{3,4}. The original rows agree on both parents. Now the only distinguishing
suffixes are single rows with Y sets {2,3}, {2,4}, {2,3,4}, accepted on G.
Each completes the N four-clique on 0,1,5 and the suffix site on H. Removing
5 destroys the test. A rule that requires a separate fresh copy of the full
old witness misses this surviving distinction.

[check_obstruction_projection.py](check_obstruction_projection.py) checks the
local test against the complete [3,4] signatures for all admitted pairs of
four-site parents for each of the four subproposals. It also checks the two
route calculations and the example with mandatory reuse.
