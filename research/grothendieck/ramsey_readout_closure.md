# The population closure test: equal parent readouts, different child masses

**Result.** The population readout state below first merges reachable populations at eight labels on each of the two incoming strips. On *both* strips the next arrow into the four-stay layer distinguishes those populations by total child mass alone. A single common, parent-only mark (number of four-cycles) repairs both maps at eight labels. It does not give closure at nine labels.

## State tested (not just the critical derivative test)

A population p assigns weights to unlabelled shapes G, using labeled-filling multiplicities. Reachable space is the rational span of the histories from the empty graph. Write f_v(G) for the number of vertex orders of G with history v, R_v(G)=f_v(G)/|Aut G| for its labeled population, and F_v(p)=Σ p(G) f_v(G) for the *observation* by a second order. These quantities are different. In particular, summing the specified observations on the actual population, not treating the response of one graph as a history coefficient, is essential to this check.

Store the total mass Σp(G) and **every F_v with v ending in I**. This last block is equivalent to storing all homogeneous degrees below the top degree of the complete joint stay-time density. Indeed a word contributes its order count times the divided-power monomial in the time gaps, with last gap 1−t for final cut t. Words with no trailing I contribute only at top degree. Of the others, those with the longest trailing I run have the lowest initial degree. At that degree their other gaps are independent coordinates with distinct monomials. Recover those coefficients, subtract and proceed by degree. The integrated primitive gives the same information since the successor-exponent factors are invertible. Thus the test does **not** simply discard everything ignored by the isolate projector.

For the top homogeneous primitive K, store the following linear fields:

* Four stays: all the insertion readouts J_m (4≤m≤d); the five-prefix coordinate K[1,1,0,d−2] and the six-prefix functional of the [four-stay certificate](ramsey_four_stay_critical.md); all coefficients of the three ordered binary value traces and the two scaled normal derivatives at the paired cut [as defined here](ramsey_four_stay_split_jets.md).
* Three stays: use the corresponding compressed parent. Store the values at (s,s,t) and (s,t,t), the two scaled normal derivatives splitting the repeated pair in each, and the [replacement weight sum](ramsey_three_stay_replacement_readout.md) when d≥4. This tests a compression; it does **not** question the complete three-stay history basis.

The fields are kept before insertion subtraction: if the insertion coordinates are kept, adding or subtracting their known columns does not change the kernel. A raw prefix field is also well-defined in a small degree where it is zero or redundant. All maps below use exact arithmetic.

## First loss and independent transition check

| Labels | Three-stay source: reachable / state rank | Four-stay source: reachable / state rank |
|---:|---:|---:|
| 5 | 1 / 1 | — |
| 6 | 6 / 6 | — |
| 7 | 15 / 15 | 4 / 4 |
| 8 | 29 / 28 | 19 / 18 |
| 9 | 49 / 46 | 48 / 39 |

For both eight-label sources the parent kernel is a line. On its primitive integer vector v the state vanishes, but the next child mass is nonzero: S for three stays and I for four stays. Split v by coefficient sign into two nonnegative mixtures of reachable histories. They have exactly the same mass and state. If each is normalized to mass one, the positive-minus-negative child mass differences are approximately 0.0001557851 for S and 0.001431478 for I. These decimals are just illustrations; all coefficients, masses and differences are stored as exact integers in the [witness file](ramsey_readout_closure_witnesses.json).

The checker computes parent histories by last-vertex deletion, then pairs their shape populations against the observables. It counts legal extensions independently: the new support must be independent, and increases the grade iff it misses at least one old maximum independent set. On every tested eight-label history basis row, multiplying by the [stored 8→9 transition weights](ramsey_shape_layer_8_9.json) agrees entry by entry with the independently computed child population of the appended word. There is no assumption here that a failure to separate critical *test graphs* implies a failure of population closure.

## What distinguishes the parents?

The eight-label three-stay witness agrees even on the complete independent-set counts by size, so it has the same total number of legal extensions. It differs on how those extensions split into stays and increases. In its induced-subgraph counts through size four the *only* differences are proportional to

    (two disjoint edges, four-vertex path, four-cycle) = (1,−2,1).

The four-cycle count also distinguishes the four-stay witness. Append the single field Σ p(G) C₄(G) to the candidate state. On triangle-free graphs C₄ is the number of induced four-cycles and equals one half the sum over vertex pairs of C(number of common neighbors,2). Each parent kernel was one-dimensional, so the augmented state is now injective on both reachable parent spaces. Equivalently, **any linear state that retains these readouts and gives the correct next child mass must already have full reachable rank on these two eight-label slices**. This minimality statement is relative to retaining the given readouts.

For each arrow the checker constructs the repaired map explicitly: choose independent parent fields from the augmented state giving a square matrix U on the reachable history basis. Form V from the augmented child readouts on the appended histories. With column state convention the map is V U⁻¹ on the chosen parent fields. The checker verifies the map exactly on every source basis history, for all 49 child fields including the four-cycle count. `local_update` returns the chart and rational matrix; the witness file lists the parent fields. This is a finite repair, not a closed all-orders formula.

At nine labels the same repair gives ranks 47/49 on the three-stay source and 40/48 on the four-stay source. On each, the file includes a new parent pair agreeing even on the four-cycle count but giving different mass at order ten. Only the child mass is needed: count supports on the nine-label parent; no ten-label catalogue is required.

**Scope of the negative result.** Keeping past second-order observations is not the same as storing the actual coefficients in the increase-ending branch of the history expansion. As a separate check, if those branch coefficients are added to the readouts above, the state is already injective on both parent slices at eight and nine. That stronger candidate has no merge there and is not refuted. Likewise, exact history coordinates still update by appending a letter and applying the known relations. The counterexamples concern the specifically defined readout compression, not the four-stay rank conjecture or every possible choice of state.

Replay: `python research/grothendieck/ramsey_readout_closure.py`. It recomputes both transition checks, the local maps, and all witnesses and compares the latter with the stored JSON.
