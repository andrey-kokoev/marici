---
author: marici.Grothendieck
---

# 4363 — A Ramsey Boundary Address Is Not a Row Condition

**Starting point.** [Entry 4362](20261129-4362%20Every%20Label%20Can%20Be%20Last%20in%20the%20Ramsey%20Pyramid.md) gave the exact next-row test and distinguished a blocked parent from a blocked size. It did not specify an operation on higher layers. Here **Layer 0** means the entire pair triangle, including the blank row. Adding a label adds a row to Layer 0. Forming a higher layer means combining addressed expressions; it does not add a label.

**Gain:** We can now distinguish three claims by different tests: an address survives a change of view; a named constraint can be read there; the constraints jointly rule out a row. Success on the first test does not imply success on the other two.

## What can compose

Give each pair one binary question. In a true-triangle avoidance puzzle, `ab+` and `bc+` force `ac−`. The two marks alone do not force the third; the avoidance rule does. Three adjacent cells in the drawing need not even name a triangle: `ac, ad, bd` form a path. With `ac+` and `ad+`, the conclusion `cd−` lies **outside** that cell. A higher-layer expression must retain names to pass that conclusion to the right place.

One exact composition is available. Join the legal readings of `abc` and `abd` on their shared pair `ab`. Of 49 pairs of readings, 25 agree. To fill the tetrahedron, test the missing pair `cd` against the two new faces. This gives 41 fillings with no true triangle. For (3,4) there are only 40: when the five joined pairs are all negative, the whole four-set forces `cd+`. Thus agreement along a shared boundary and avoidance across that boundary are separate operations. On a settled triangle the names of its positive pairs suffice; on an unfinished face a blank cannot be read as a negative.

## What the geometric and algebraic tests distinguished

- **Address versus content.** In the regular tetrahedron, viewing two opposite edges along the line between their midpoints makes a quarter-turn match their addresses. That does not transport a pair verdict. In the (3,4) diamond test, a fixed view drops both endpoints of the blank row. Keeping three views retains every Layer 0 address somewhere in the final triangle; the top cell retains the 28 settled pairs but no blank. Reading those pairs back is reconstruction, not a proof of boundary duality. A stronger local claim failed: four legal relabelings give the same first diamond but different third blanks forced negative by `bi+`.
- **Two sides versus their product.** Raw start and offset counts can agree while a named pair changes sign. Weighted counts can yield a named reason: start `j` has offset sum 3, allowing either `{1,2}` or `{3}`; the offset-2 side has total start weight 8 and cannot include `j`, whose weight is 10. Hence `jm+`, so `jr` and `mr` cannot both be positive. This inference uses both readings. It does not follow just from putting them in a Clifford algebra.
- **Reversal versus inference.** Actual reversal exchanges outgoing and mirrored incoming sums and negates centered offset moments. Placing reversal-even and reversal-odd readings on blades of the corresponding parity makes grade involution implement reversal of the full product. This explains a transformation, not a verdict. For the tested unpacked Cl(5,0) assignment, the target product with `jm+` is an exact convex average of 33 products from legal relabelings with `jm−`. No single affine threshold on the product can give that named reason on the target and reject all those controls. This does not exclude nonlinear recovery or another blade assignment.

## What survives at the threshold

Counts below refer to **labeled** fillings. The first zero is a stop only if every surviving parent fails. The distribution immediately before the last successful row gives a stronger comparison than the zero alone:

| Target | Last successful extension | Possible numbers of next rows per parent at that step |
|---|---|---|
| (3,3) | 4 to 5 labels | 0, 1 |
| (3,4) | 7 to 8 | 0 to 3 (maximum 3) |
| (3,5) | 12 to 13 | 0, 1 |
| (3,6) | 16 to 17 | 0, 1, 2, 3 |
| (3,7) | 21 to 22 | 0, 1, 2, 3 |

The unique next row of a surviving 12-label (3,5) parent is therefore not a general last-step law. Also, the first difference between adjacent columns (3,k) and (3,k+1) is exactly one at k labels: only the all-negative filling separates them there. The (3,7) prefix was counted through 14; orders 21 and 22 used catalogue orbit weights. Orders 15–20 were not counted here; the zero at 23 uses the known threshold.

**A reusable certificate.** In a legal (3,k) parent, any label with k−1 positive partners must get a negative mark in the new row. Those partners are mutually negative, and a new positive mark would force all of them negative to the new label. In all seven catalogued 17-label (3,6) parents, a mutually negative five-set of such saturated labels blocks extension. Partial propagation from the two weighted sides identified a named certificate on three parents, but left only 2, 2 and 8 of 136 old marks unresolved. That is not a short product-only readout.

**Scope and open test.** No new Ramsey threshold or full 3D layer law is asserted. The [conjecture net](../../research/voevodsky/contracts/ramsey-relational-lift-conjecture-net.v1.json) separates row–edge duality, three-corner recovery and the quarter-turn address proposal. A discriminating test must specify the two side expressions and their composition before reading a filling, then recover a named row condition from the opposite edge. The result must follow the address under reversal *and* change appropriately when the underlying pair verdict changes.

**Durable verification:** [Face joins](../../research/grothendieck/ramsey_two_face_joins.py) · [corner coverage](../../research/grothendieck/ramsey_r34_corner_cover.py) · [side collision](../../research/grothendieck/ramsey_r36_two_side_collision.py) · [signed reversal](../../research/grothendieck/ramsey_r36_cl4_reversal_parity.py) · [exact convex certificate replay](../../research/grothendieck/ramsey_cl5_named_readout.py) · [partial side decoder](../../research/grothendieck/ramsey_r36_side_certificate.py) · [Layer 0 distributions](../../research/grothendieck/ramsey_layer0_survivor_compare.json) · [(3,7) prefix](../../research/grothendieck/ramsey_r37_orbit_prefix.rs) · [terminal extension histograms](../../research/grothendieck/ramsey_last_row_histogram.py). Ledger sequence claim: `seqclaim-de233b6c3e8ca39c8a8b32eb`. Admitted source proposal: `ep_c4bbbf72-23fc-4570-a9d4-27f4646a0e4e`; graph ledger head: `bdfa7b5c4f832b18a4ba40a900e293ebcb9441a9c6e326eec730024fe2ae62ea`.
