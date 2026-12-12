# Contact structures and extensions

**Required for Ramsey work.** Apply the [claim checklist and both inverse tests](AGENTS.md).
A legal extension is not a verified reversible move. For a proposed move F
and return R, prove R(F(s)) = s for every admitted source and F(R(t)) = t
for every admitted target. Recover the full marked state in each test.
The containment and extension results in section 6 do not establish either law.

## Formal specification

For the following definitions and proofs, the Agda source is authoritative.
Run `agda --safe --ignore-interfaces -Werror ContactLanguage.agda` in this directory.

- [Contact.agda](Contact.agda): `Shape` counts sites. `end` is zero. `step` adds one.
  `Graph` stores one row per addition. The last site is `apex`. Y and N are
  aliases of red and blue. `reverse-forward` and `forward-reverse` prove exact
  recovery for ordered tables with unchanged mark data. The source includes
  the chosen row. This does not prove a rule for selecting that row.
- [Extension.agda](Extension.agda): `r c` stores the prohibited order minus three.
  For example, `[4,5]` uses `step end` for Y and `step (step end)` for N.
  `admit`, `restrictLegal` and `necessary` give both directions of the one-row
  test. `E` uses ordered rows with proof of legality. `prefixLegal` and `stops`
  give the prefix and saturation results. The proofs reuse `AbstractConeExtension`
  and the colors of `AbstractDiagonalBoundary`.
- [Embedding.agda](Embedding.agda): `Copy` is an unmarked injection that preserves
  contacts. `inherited` proves that a copy inherits legality. `Height` and
  `MaximumOrder` specify exact values as predicates. They do not prove existence.

- [Restriction.agda](Restriction.agda): `Independent` requires an allowed row
  that violates exactly the indexed restriction. `Redundant` means that all
  allowed rows that satisfy the other restrictions satisfy this one too.
  `excludes` and `redundant` prove that redundancy is equivalent to the absence
  of a witness. Count a clique once, not once per ordering.
- [PathRestrictions.agda](PathRestrictions.agda): under [3,3], take the Y path
  a-b-c-d and all 16 possible new rows. `miss` and `check` identify the six
  restrictions with `Pass`. The four outer pairs ab, cd, ac and bd each have
  a private violation. Either bc or ad can be omitted, but not both: NYYN
  violates exactly those two. YNNY gives a legal extension. Thus a deletion
  test must use the current list, not the list before previous deletions.

- [ContactDependence.agda](ContactDependence.agda): `Test` takes a target group Q
  of color c, a finite list of the other groups P of color c with decidable
  membership, and the opposite groups D. Use all rows. For a legal graph,
  list all boundary cliques of both colors exactly once. This module accepts
  the groups as input. It does not certify an enumeration from a graph.
  Choose one site from each P minus Q. Choices may repeat. No D may be a
  subset of the selected sites. `extract` and `construct` prove equivalence
  between such a selection and independence. `dependence` and `obstruction`
  prove equivalence between redundancy and absence of such a selection.
  `trapped` gives a sufficient local test: for each site v of one D, some
  P minus Q is contained in {v}. An empty difference already prevents a
  selection. These are implications about existence, not inverse operations.

- [Saturation.agda](Saturation.agda): a boundary clique of color c has order
  r_c minus one. A set S hits the Y boundary cliques if it meets each one.
  `minimalSubset` reduces any such S to a subset that still hits all of them
  and has no proper subset with that property. This does not minimize size.
  For a legal graph, `necessaryBlock` and `sufficientBlock` prove that the
  graph is saturated exactly when each minimal hit set contains an N boundary
  clique. Assign N to sites in S and Y to the other sites. The proof uses the
  graph directly. It needs no supplied list of cliques. Reduction to a subset
  is not a reversible move.
- [SaturationExamples.agda](SaturationExamples.agda): under [3,3] the four-site
  path admits YNNY. The resulting pentagon is saturated under addition.
  This test does not assert maximum order.

- [TransversalStep.agda](TransversalStep.agda): let p be the added site with row x.
  The link family L_c consists of old c-cliques of order r_c minus two whose
  sites all have contact c with p. Keep all old boundary groups. Add p to
  each member of L_c to obtain exactly the new boundary groups (`Side.split`,
  `Side.join`). For the Y hitting sets, there are two disjoint cases:
  1. Without p: take all old-site sets that contain some old minimal hitting
     set and meet every Y link group. Keep the inclusion-minimal sets across
     this entire family (`without`, `buildWithout`).
  2. With p: add p to each old minimal hitting set that misses at least one
     Y link group (`withApex`, `buildWith`).

  For a legal child, saturation is equivalent to both parts of `Update.Test`.
  Each set in case 1 must contain an old N boundary group. In case 2 its old
  part must contain an old N boundary group or a whole N link group. The
  proofs are `required` and `sufficient`. They do not assert that the family
  of minimal sets alone recovers the ordered graph or the added row.

- [Forecast.agda](Forecast.agda): a plan gives all future contact rows in order.
  For legal parents with fixed labels and rule, `predict` compares the same
  plan of length t. For each color c, agreement on the clique tests in all
  subsets at orders max(2, r_c - t) through r_c - 1 suffices. Use `predict`
  in both directions. `Move.advance` reduces the forecast length by one.
  A layer records which groups occur, not just how many. `Future` compares
  all plan tests. `shift` preserves this equivalence after the same row.
  `coarsest` shows that equal descriptions that answer all plan tests exactly
  must have equal futures. This is not a claim about storage size or reversal.
- [ForecastExamples.agda](ForecastExamples.agda): two differently colored
  pairs under [5,5] agree on all two-site plans. Three all-Y rows separate
  them. Conversely, two labeled [3,3] pentagons differ on a pair but have
  identical futures because both are saturated.

- [LiveFutures.agda](LiveFutures.agda): keep the labels a,b,c,d fixed. Under
  [3,3], the Y paths a-b-c-d and a-c-b-d both admit exactly YNNY. Two more
  sites would both have this row on the old sites. Their mutual contact
  would close a triangle at a or b. Thus `liveFuture` compares all plans.
  Delete d from each path. The row NNY now distinguishes the parents
  (`distinctParents`). This is not a pair of nonisomorphic graphs.
- [PairObservation.agda](PairObservation.agda): restrict to any two distinct
  labels. Add r_Y minus two sites. Give every new pair color Y. `rejectY`
  and `acceptN` prove that this plan succeeds exactly for an N pair. For
  every rule in this specification, `recoverPairs` and `observePairs` equate
  agreement of pair futures with pointwise equality of contacts. `faithful`
  applies to any description that answers this one test per pair. It does
  not recover marks, prove graph term equality or give a bit-count bound.

### Bounded removal and prediction

- [Visibility.agda](Visibility.agda): `Budget.Agree D T` compares the same
  deletion of at most D old sites and the same plan of at most T additions.
  Keep all new sites. Use the original labels. `Keep` ignores the entries for
  deleted sites. Do not require the plan to be legal before deletion. This
  test does not permit deletion of a new site or interleaved legality tests.
  `lessDeletion` and `lessGrowth` reduce the budgets. With no removal,
  agreement for all T is exactly `Future` (`base`, `recoverBase`).
  `excludes` and `complete` prove that agreement is equivalent to the absence
  of a separating test. A test must hit all prohibited cliques of one result
  and miss one prohibited clique of the other. Use either direction.
- [VisibilityBound.agda](VisibilityBound.agda): `layerTest` uses a legal
  parent and k additions with all new contacts Y. This plan is legal on
  the retained sites exactly when they contain no Y clique of order r_Y-k
  (take k+s=r_Y with s nonnegative). `select` isolates any distinct pair.
  `reveal` gives a separating test for a Y edge absent from the other legal
  graph: omit n-2 old sites and add r_Y-2 sites. These are sufficient limits,
  not minimum limits for every pair of graphs.
- [VisibilityExamples.agda](VisibilityExamples.agda): for the two labeled
  paths, no removal or no addition gives agreement at all values of the
  other budget. Every positive pair of budgets gives separation. Omit d,
  then add one site with contacts N,N,Y to a,b,c. The N triangle on a,b
  and the new site survives only in the second result.

For a fixed plan and direction the following is a set description of the
separating test. Use the old parts of the prohibited cliques in the first
result as a family F. Choose one prohibited clique in the second result;
let B be its old part. A deletion set must hit each A minus B for A in F
and avoid B. If any difference is empty this choice fails. Minimize the
number of deletions over the choices of B, both directions and the plans
within the addition limit. If no test works, no minimum exists. This is a
prose optimization formula, not a verified minimization algorithm.

### One test for construction and observation

[ContactDuality.agda](ContactDuality.agda) represents an upward family F by
membership on selected sites (N in a row). Write D(F)(S) = not F(V minus S).
Thus S meets every member of F. `anti`, `transpose`, `embed` and
`recoverFamily` give order reversal, the antitone Galois law and double
application for decidable upward families. Recovery means both membership
implications. It does not mean recovery of an original list of generators.

`Gap F G` selects S in D(F) but not G. `exchange` swaps the two upward
families and complements S. `cover` and `exclude` characterize the absence
of a witness by inclusion D(F) in G for decidable G.

- `Build.construction`: use the families of sets containing a Y or N
  boundary clique. S names the N contacts. The test is exactly `Pass`.
  For a legal parent this determines legality of the addition.
- `Observe.from` and `Observe.to`: fix the full plan p. Let Vg and Vh
  contain sets of old sites that, with all proposed sites, contain a
  prohibited clique. Use F = Vg and G = D(Vh). S names the deleted sites.
  The test says g passes and h fails. Reverse the parents for the other
  direction. Each mask keeps its deletion count; complementing the mask
  need not preserve that count.
- `Unbounded.sound` and `Unbounded.complete`: for fixed p and arbitrary
  old-site removals, no such directional test succeeds iff Vh is contained
  in Vg. Apply twice for equality. This removes the deletion bound only,
  not the need to specify p. These results do not identify a construction
  row with a deletion witness or prove inverse laws for marked graphs.

### Family growth and recovery

[FamilyGrowth.agda](FamilyGrowth.agda): fix a color c, an order s ≥ 1,
old sites V, an added site p and its contact row x. Let F(S) mean that S
contains a c clique of order s. Let L(S) test order s-1 on the intersection
of S with the c neighbors of p. Order zero always succeeds. For S in V,
the child H satisfies H(S) = F(S) and H(S+p) = F(S) or L(S). `Grow.split`
and `Grow.join` prove both directions. `Slice.switch` exchanges the two
slices under duality: D(H)(S+p) = D(F)(S), and D(H)(S) = D(F)(S) and
D(L)(S). Thus the parent dual is the slice that includes p. Duality does
not change an increase in site count into a decrease. These equations
compare membership. They do not recover x from an arbitrary layer.

[PairRoundTrip.agda](PairRoundTrip.agda): `MovePair` uses an ordered table
of Boolean answers to the Y pair test on all subsets. `Realizes` requires
that all answers agree with some graph. `canonical` supplies such a table
for every graph. Neither move takes a graph or realization proof as input.
The source is a realizable parent table, a row and arbitrary marks. The
child table and unchanged marks form the target. The last site p is fixed.
`forwardPair` tests for an old Y pair or a selected Y neighbor of a selected
p. `reversePair` reads the parent on sets without p and reads contact i on
{i,p}. `Proof.reverseForward` recovers every source entry, every row color
and the marks. `Proof.forwardReverse` recovers every target entry and the
marks. Both use pointwise equality, with no relabeling. The moves apply to
all graphs; use `Pass` separately for legality. This is a lossless encoding,
not a storage reduction or a proof for arbitrary Boolean tables.

### Which changes determine an incoming row?

[Delta.agda](Delta.agda): fix the ordered parent g. Compare two rows x,y.
For each color c and order k ≥ 3, `Change` tests the link of order k-1
and excludes old k-cliques on the selected set. Its index s is k-3.
`showTri` and `readTri` identify the change at order three on {i,j} with
an old c edge ij and two new c contacts. `extract` and `propagate` show
that inclusion of these labeled triangle results is equivalent to inclusion
of all changes of orders ≥ 3. Use both directions for equality. This does
not apply to counts. `oneWay` shows that two rows with the same results
can lose at most one Y and gain at most one Y. Two losses would destroy
a Y triangle or create an N triangle, according to the old pair color.
`Collision.distinct` and `Collision.identical` give n+1 distinct rows with
the same changes on the all-Y parent: no Y or exactly one Y. These tests
concern all rows. In prose, the example is also legal under [n+3,3]:
there are too few sites for the Y prohibition and no old N edge.

Checksum and inverse laws (mathematical proof, not Agda): number the old
positions 1 through n. Keep g, the order, the rule and all marks fixed.
Encode a row by its labeled new triangles of both colors and the sum of
its Y positions modulo n+1. Decode by enumerating rows with those data.
Admit only targets realized by a row. For a legal-only domain restrict
both the search and the target condition to legal rows. If two candidates
differ, their sums differ by i, -j or i-j for distinct positions i,j.
None is zero modulo n+1. Thus decoding after encoding recovers the unique
original row, with all other state unchanged. Encoding after decoding
recovers the admitted target because the search requires every entry to
match. No copy of the row is needed. The collision example forces n+1
possible extra values in the worst case over parents and rules. This is
not a bound on total storage or an optimum for each fixed rule.

### Sharp threshold for [5,5]

Fix a legal ordered parent under [a,b] and all marks. An old position i
can differ between two legal rows with identical labeled triangle data
iff both its Y and N neighborhoods avoid a Y clique of order a-1 and an
N clique of order b-1. [DeltaBound.agda](DeltaBound.agda), `bothSides`,
proves necessity. Order the two rows so that the first assigns Y at i.
An old Y neighbor j must get N in that row or the Y triangle would be
lost. Apply the opposite argument in the second row for N neighbors.
This works even if a second contact changes.

Sufficiency (prose): assign each j other than i the opposite of its
contact with i. Either color at i works. No monochromatic triangle uses
the new pair at i. A new prohibition that avoids i would require a
boundary clique in one of the two neighborhoods. Thus the rows are legal
and have identical triangle data. The criterion concerns existence of
some ambiguous rows, not every row at the specified parent.

Consequently n ≤ 1 + 2(R(a-1,b-1)-1) whenever ambiguity occurs. For
[5,5], R(4,4)=18 gives n ≤ 35. See Radziszowski, [Small Ramsey Numbers](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS1),
section 2, Greenwood and Gleason. [check_delta_55.py](check_delta_55.py)
checks the matching example: two Paley blocks of order 17 with the
complementary residue test across blocks. Two more positions see the
blocks in opposite colors. The two choices for their mutual contact
produce legal children on 36 sites with the same 1632 labeled triangles.
The numerical threshold uses the published bound and an exhaustive check
of these two graphs, not an Agda proof of R(4,4) or of the example.

For n ≥ 36, encode a legal row by its labeled new monochromatic triangles.
Keep the ordered parent, rule and marks fixed. Decode by searching legal
rows. Admit only realizable data. In prose: decoding after encoding returns
the exact row by uniqueness. Encoding after decoding returns every input
triangle entry by the search condition. Neither operation changes marks.
This does not reconstruct an unknown parent. Related work: Pouzet, Si
Kaddour and Trotignon, [Theorem 1.2](https://cdm.ucalgary.ca/article/download/62075/46713)
characterizes possible graph differences for identical homogeneous triples;
it does not supply the fixed-rule threshold here.

Structural interpretation (prose): restrictions to ordered subsets are the
face operations of an augmented semi-simplicial set, with the empty graph
at the empty ordinal. See Dyckerhoff and Kapranov, Higher Segal spaces I,
`1212-3563v1:p12` and `1212-3563v1:p102` in the local PDF index, for the
terminology. The counterexample rules out a well-defined last face on the
classes defined by `Future`. If a description supports restriction to every
pair and then answers all plans, `faithful` applies. This implication does
not require a Segal condition or assert that last-site deletion alone gives
access to every pair.

General sharpness argument (prose): fix a color c and 2 <= s < r_c. Start
with s sites, all pairs c. In the second parent change one pair. Both parents
are legal. All clique layers above s are empty. Add r_c - s sites, assigning
c to all new pairs. Only the first result violates the rule. Thus larger
orders alone cannot replace the bottom required layer in general. This does
not prove that every layer must be stored separately: pairs determine all
higher layers.

The simultaneous clause test for arbitrary t, numerical residual identities
and catalogue results below are not Agda theorems here.

## 1. Objects and rules

A site is an element of a finite set V. A pair is a two-element subset of V.
A contact state is Y or N. N is a color. It does not mean that a pair is absent.
A graph G = (V, c) assigns exactly one color c(ij) to each pair. Its order is |V|.
All pairs of existing sites have assigned colors. Only future sites are absent.

A rule r = (r_Y, r_N) specifies two prohibited orders, each at least 3.
A c-clique is a set in which each pair has color c. The empty set and each
singleton satisfy this condition for both colors. G is legal under r if it has
no c-clique of order r_c, for either color c. A construction state is (r, G).
Include marks and an order of addition only if the problem requires them.
A mark specifies a site or an ordered list of sites that a map must preserve.

Use [a,b] for the rule (a,b), not for a graph or its order. Write M(r) for
the maximum legal order. A maximum graph has order M(r). Finiteness follows
from the finite Ramsey theorem. The notation does not supply the value.

## 2. Maps and operations

A copy of G in H is an injection of sites that preserves the color of every
pair. Write G <= H if such a copy exists. This is induced containment.
An isomorphism is a bijective copy. A change of labels is not a color exchange.
A color exchange also interchanges the two entries of the rule.

Restriction to S retains exactly the sites in S and their pair colors.
An addition G+x retains G and assigns a color x(i) to the pair of each old
site i with one specified new site. Deletion of that site recovers G. To
recover G and x, record the deleted row as well. An unmarked graph need not
identify which site was last. A recoloring changes an existing pair. It is
not an addition. A rule change changes legality tests, not pair colors.

A construction sequence lists the operations. A chain of copies establishes
existence of nested images, not a unique history. For a fixed rule, any order
of addition of the remaining sites in a legal host gives legal intermediate
graphs. This follows because restriction preserves legality.

## 3. Exact extension test

Fix a legal state. For t specified new sites W disjoint from V, let E_t(G;r)
be the set of assignments to all pairs that meet W and give a legal graph.
Take E_0 to contain the empty assignment. For t=1 write E(G;r).

For each color c, take each old c-clique Q and each nonempty subset T of W
with |Q|+|T|=r_c. Require at least one pair in
Q union T that meets T to have the other color. These conditions are necessary
and sufficient. Each violation is a prohibited clique. Each new prohibited
clique gives one violation. Q may be empty.

For t=1 this becomes: for each old c-clique Q of order r_c-1, at least one
i in Q must have x(i) different from c. This is a simultaneous test of the
whole row. It is not a list of independent choices for individual pairs.
For t=2, also test the old c-cliques of order r_c-2 against both rows and
the pair between the new sites. Two individually legal rows need not work
together.

A restriction is redundant relative to a specified list and assignment domain
if removal does not change the permitted set. Otherwise it is independent of
the remaining list: some assignment satisfies the others but violates it.
An obstruction to a given assignment is a violated condition. An obstruction
to existence must exclude every assignment in the specified domain. A minimal
inconsistent list has no inconsistent proper sublist. Minimal does not mean
smallest by number of conditions.

## 4. Quantifiers and comparisons

- Legal row: x belongs to E(G;r).
- Saturated under addition: E(G;r) is empty.
- Maximal in a specified host: no remaining host site gives a legal row with
  its prescribed contacts to the specified copy. State the rule for this test.
- Extension height h(G;r): largest t with E_t nonempty. It is zero at saturation.
  Otherwise it is 1 + max over legal x of h(G+x;r).
- Maximum order: M(r) = h(empty;r). The recurrence is exact, not an efficient
  evaluation or a new numerical bound.
- A row reaches order m > |V| if it is legal and h(G+x;r) >= m-|V|-1.
- Catalogue support: the set of host indices with at least one specified copy
  or chain of copies. Count a host once. Specify the marks, permitted color
  exchanges, intermediate orders and rules. Empty support excludes only that test.

For equal orders and a specified bijection of old sites, compare E_t after
transport of the old labels. Equality for t=1 means equal legal rows. Equality
for every t means equal continuation sets under this bijection. Equal numbers
of rows, equal height and isomorphism are different tests. A description is
sufficient for a specified test if equal descriptions always give equal test
results. A claim of smallest size also needs a measure of size.

## 5. Numerical consequences, not additional rules

For a nonempty old c-clique Q of order s < r_c, let d_c(Q) count outside
sites joined in c to all of Q. The induced graph on these sites avoids a
c-clique of order r_c-s and the other prohibited clique. Thus a bound B_c(s)
is R(r_c-s, r_other)-1, with R(1,b)=1. Define the residual u_c(Q)=B_c(s)-d_c(Q).
Use the color c explicitly for singletons. Under [5,5] the bounds for orders
1 through 4 are 24, 13, 4, 0. Under [4,4] they are 8, 3, 0.

An old residual decreases by one exactly when all new contacts to Q have
color c. The common count of a new c-pair {i,new} is the number of old j
with c(ij)=x(j)=c. All other old residuals at that level stay the same.

For [k,k], let F_s count all single-color s-cliques, s >= 2. Let U_s sum
residuals over them. Each (s+1)-clique contributes to s+1 common counts.
Therefore U_s = B(s) F_s - (s+1) F_(s+1), for 2 <= s < k. Write L and Q4
for the numbers of new single-color triangles and four-cliques. Under [5,5]:

    change in U_2 = 13 |V| - 3 L
    change in U_3 = 4 L - 4 Q4

Nonnegative pair residuals do not suffice. In the 28-site joined examples,
a fifth copy of the added row leaves minimum pair residual 2 but creates an
N five-clique. At order r_c-1 the bound is zero. Testing old cliques at this
level is exactly the one-row test in section 3.

A target requirement is not an upper bound. For example, at order 17 under
[4,4], every site has eight contacts of each color by the degree bounds.
A Y pair has at most three common Y sites. The eight Y neighbors of a site
have Y degrees at most three, and N degrees at most four by R(3,3)=6
(the N neighbors within this set avoid both triangles). Thus all their Y
degrees equal three. This proves the required common count. Exchange colors
for N. Do not impose these equalities at unspecified orders.

## 6. Scope of earlier checks

- `check_diagonal_capacity_step.py`: the joined 28-site graphs have empty E
  under [5,5]. The pentagon constructions of order 29 are different graphs,
  not additions to the saturated graphs. Their row counts for A, B, C are
  255542, 248070 and 253968. These are not heights.
- `check_diagonal_capacity_choice.py`: equal changes in U_2 and U_3 can give
  different numbers of legal next rows. The two-row test supplies witnesses
  of height at least two for the three 29-site graphs.
- `check_diagonal_retention.rs`: in the 328 tested hosts of order 42, the
  largest induced [4,5] order is 22 with either color order allowed. None
  contains a legal [4,4] graph of order 17. Inside a legal 22, with the
  reference eight retained, the largest [4,4] order is 14 in 306 hosts and
  15 in 22. These maxima refer to the specified chain, not arbitrary hosts.
- `--release`: no tested 14 or 15 inside a retained 22 embeds in the reference
  17. This does not assert that every 14 is saturated under addition.
- `--common`: with the reference eight fixed, 16 choices of two further
  reference sites each have support in all hosts through a legal 14 and 22.
  No fixed choice of three has that support. This is not a claim that no
  individual host permits three.
- `check_diagonal_eleventh.py`: for labels 0 through 8 followed by 15, write
  a row as the sum of 2^i for Y contacts at zero-based positions i. Of 93
  legal [4,4] rows, 1 passes both tests, 6 only the reference-17 test, 16
  only the catalogue-chain test, and 70 neither. The second test requires
  containment through a legal 14 and 22 in at least one listed 42. Row 699
  fails the order-17 requirement: its seven Y contacts include site 5, with
  only one common Y contact. At most one further Y contact is possible.
  Its catalogue support is 328. Row 698 embeds in the reference 17 and has
  empty support for this chain. Neither result excludes other routes to 42.
