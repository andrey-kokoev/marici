# Three stays: a square test for the new branch

**Proved for every n≥5.** The [dual uniqueness proof](ramsey_three_stay_dual_uniqueness.md) closes the induction below. The only infeasible candidate triples start with stays at 2 and 3, and the only relation among the other histories is `IISSS` = `ISISS` followed by n−5 increases. The [joint corner certificate](ramsey_three_stay_joint_corner.md) also gives finite checks through n=32.

## What works at all orders

The candidate triples are drawn from positions 2 through n. The first three vertices cannot require a two-vertex minimum cover in a triangle-free graph. This removes n−3 triples. To have three stays by the fifth vertex, its prefix must have independence number two. Every vertex then has degree at most two (its neighbors are independent) and at least two (its nonneighbors form a clique of size at most two). Thus the prefix is a five-cycle. Its first two vertices are equally often adjacent and nonadjacent, giving 60 orders of each type. Reorder just those five vertices and keep the suffix fixed. This proves the equality on every final graph, not just on five labels. The rank is at most U(n)=C(n−1,3)−(n−3)−1.

At order n, adjoining an isolate to a graph adds an I at every insertion position in its order-count vector (count repeated words with multiplicity). This linear operation on word vectors is injective: choose an input word with the largest leading run of I in a nonzero combination. Its output with one extra leading I can only arise from that word, with positive multiplicity. Thus padding old test graphs preserves their independence.

For a word w, let Θw be the signed sum over subsets of its I positions: erase those I letters and append the same number of I letters to the end. Each coefficient has sign (−1) to the power of the subset size. Θ(wI)=0. Also **every Θ test vanishes on every isolate-padded graph**. In detail, evaluation on an isolate-padded graph acts on a word by the derivative ∂ that erases one I in all ways. Write Θw as the sum of (−1)^k (∂^k w) I^k / k!. Differentiate: the contribution from the appended run cancels the preceding term. Hence ∂Θw=0.

Θ acts on history functions, not merely formal strings: evaluating (∂^k w) on a graph inserts k named isolates into w in reverse, and appending I^k evaluates on all ordered k grade-lowering deletions. Equivalently f_{Θw}(G)=f_w(ΠG), with Π the isolate projector in the [last-arrow proof](ramsey_last_arrow_separator.md). Thus a raw history relation remains a relation after Θ. In fact the rank argument below only needs the padded-graph vanishing identity.

## A small induction certificate

Use the Θ tests for the words with last stay at n and earlier stays i,j, with 2≤i<j<n, (i,j)≠(2,3). Their number is U(n)−U(n−1)=C(n−2,2)−1, denoted h. If their evaluation on h new graphs gives a nonsingular square matrix, these h graph columns are independent modulo *all* padded graphs. Thus the old rank increases by at least h. The upper bound makes this sharp if the old layer was sharp. Start with the five-cycle at n=5. This also proves that the reachable incoming images have zero intersection on each verified order n≥6: the sole relation among feasible words ends in I. At n=5 the seed equality is within the stay branch.

Here is one explicit square family, with no search for pivots or final shape catalogue. Set d=n−3. Use three nonadjacent centers; use d−b outside vertices with center mask 1, b−c with mask 3, and c with mask 7. Run over 2≤b≤d, 1≤c≤b. For d≥4 omit (d,d−1) and replace it with the disconnected union of a star with d−2 leaves and a path on four vertices (outside masks 1 repeated d−2 times, then 2 and 6). At d=3 omit (3,1) and use outside masks 1,5,6 and one edge between the centers with bits 1 and 2. This last graph is a five-cycle with a pendant leaf. The rank test is insensitive to the normalization by shape automorphisms.

[Certificate checker](ramsey_three_stay_strip.py): compute the independence number by maximizing over eight center masks, and group last vertices of each outside type with their multiplicity. Evaluate the integer word counts against the signed tests and take the determinant modulo 1009. In increasing order n=6,…,14 the residues are **24, 979, 635, 967, 675, 272, 549, 934, 610**. All are nonzero. The full ranks from n=5 through 14 are 1,6,15,29,49,76,111,155,209,274. Replay: `python research/grothendieck/ramsey_three_stay_strip.py --through 14`.

**All-orders partial result:** an [eleven-template polynomial identity](ramsey_three_stay_nested_identity.md) proves the omitted nested row is redundant for every d≥5. This explains the need to change the nested family, but does not prove a single replacement suffices.

**Symbolic lower bound:** [third differences recover the interior](ramsey_three_stay_interior.md). For d≥7 this leaves at most 6d−16 critical directions unresolved, rather than a quadratic number.

**Boundary recovery:** the [zero-face and first derivative inverse](ramsey_three_stay_face_recovery.md) reduces the bound on unresolved critical directions to 2d−2. It uses the value and a derivative at coincident cuts; a scalar coefficient recurrence recovers the full signed template combination on the stated subspace.

**Corner reduction:** a [two-face inverse](ramsey_three_stay_corner_reduction.md) determines every feasible nested combination from its critical response and at most 26 corner coefficients, independent of order. The known relation fixes one normalization, leaving at most 25 possible additional parameters.

**Gate closed:** the normalized dual null test has a nonsingular 12-equation seed, affine rows, and a first-order slope recurrence. See the [all-orders proof](ramsey_three_stay_dual_uniqueness.md).
