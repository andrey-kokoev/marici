# Prior-research clues for the root-mixture conjecture

This is a review of existing repository research, not a new computation or literature-wide search. Scripts and certificate generators were not rerun. Historical computational claims below retain their stated verification and catalogue assumptions. ROOT-MIX-07 is not proved or refuted by transferring conclusions from a different relaxation.

## 1. Exact fractional equality is stronger than the original threshold objective

The original objective needs an attaining integer order n and a universal upper bound strictly below n+1. It does not require the real-valued relaxation optimum to equal n. ROOT-MIX-05 already illustrates this: full actual capacity eight and mixture upper bound 25/3 still give the same integer threshold after rounding.

Earlier repair work explicitly separated these questions. [GA-DUAL-08](ramsey_hodge_dual_repair_conjectures.md) gives fractional repair cost 18/5 versus integer cost four on C_6. [GA-MATCH-34/35](ramsey_repair_rounding_and_exterior_obstructions.md) keep rounded equality and bounded rounding gap as separate open claims. The disjoint-edge controls have fractional cost 2^n/(2^n−1) and integer cost two. These are slot-repair problems, not root-mixture capacity, but they demonstrate why a fractional gap alone does not decide the integer objective.

Thus ROOT-MIX-07 remains a strong diagnostic conjecture. A source-derived upper certificate that stays below the next integer order could suffice even if that conjecture fails. Adding a filter after a counterexample would still require a newly stated conjecture.

## 2. A complete named construction interface already exists for arm addition

[The matchable-set state](ramsey_finish_matching.md) is exact for a fixed named core with arm additions, not arbitrary subsequent graph edits. In current notation, use K−d universal slack slots and add a slot for each installed independent arm neighborhood. Retain all independent core subsets matchable into the processed slots. Its update is

    M' = M union {Y independent: some x∈Y∩S has Y−{x}∈M}.

Only the old M is used on the right. Final acceptance requires every independent core group to be matchable. Different independent groups may use different matchings; the installed arm neighborhoods must be common to all tests.

The same prior packet records complete predecessor generation and finish-state tests for the known 17/18 boundary: one 13-point core class with four arms and twelve 12-point core classes with five arms, with no order-18 finish; an order-17 finish is constructed. This does not prove mixture integrality or a compact bound, but it supplies a complete finite reference for the exact interface. The recent failed mixture used selected witnesses, not that whole reference family.

The last-arm repair signature is also exact on the legal independent-arm domain. It can merge demands using core edge incompatibility, not just set inclusion. This is an existing source-based reduction that should be used before inventing another completion state.

## 3. Actual incidence moments have already separated successful and failed certificates

[The incidence-moment study](../chatgpt/ramsey/ramsey_incidence_moment_duality_2026-11-09.md) treats the 39 relevant 16-point, 33-edge predecessor residuals in the recorded six-port exclusion. Its exact catalogue-dependent results are:

| Weight construction | Classes certified |
|---|---:|
| Uniform independent-five-set weights | 0/39 |
| Signed vertex-additive coefficients | 19/39 |
| Signed pair-additive coefficients | 39/39 |

For the twenty first-order failures, exact rational duals prove that no vertex-additive certificate of that kind works. Pair coefficients may be signed, but their induced independent-five-set weights must be nonnegative. Pair order here is the degree of the certificate polynomial; it is NOT a claim that checking only pairs of arms suffices.

For any finite equally sized set family F with disjointness matrix D and chosen incidence matrix P, the prior packet proves an exact alternative. Either there is c with

    Pc≥0 and (dD−J)Pc>0,

or there are λ≥0, sum λ=1, and η≥0 with

    P^T(dDλ+η)=P^T 1.

The second object is a balanced pseudo-distribution at the retained incidence order. It states exactly what defeats that certificate class. This is a sharper diagnostic than asking only whether a degree filter happens to repair a small example.

There is also a concrete limit on coarse coefficient rules. On catalogue graph 1253, coefficients determined only by endpoint degrees, common-neighbor count, and five-set occurrence frequency fail, while unrestricted named pair coefficients succeed. Low interaction order does not mean coefficients can be recovered from a small local histogram.

## 4. Fractional certificates have already supplied strict integer exclusions

[The complete six-port certificate](../chatgpt/ramsey/ramsey_r37_complete_six_port_obstruction_2026-11-09.md) is conditional on catalogue completeness. It reduces the candidate to a regular source and excludes every relevant 33-edge residual with a rational disjointness-cover certificate of mass below six. The largest optimum over the 39 residuals is recorded as exactly 75/13, with matching rational primal and dual witnesses.

The important number is strictly less than six, not an integer optimum. Two 34-edge controls admit six compatible neighborhoods and satisfy the pointwise dual relation, so the certificate cannot incorrectly exclude them. These are useful negative and positive controls for a source-derived certificate law.

The missing part is a classification-independent derivation of the weights or the strict margin from predecessor structure. The existence of verified certificates on every catalogue entry is not that theorem.

## 5. Degree improvements can act through incidence guards

[The degree-floor audit](../chatgpt/ramsey/ramsey_degree_floor_and_move_admissibility.md) records a case where adding one safe edge raises the minimum degree and prevents a dangerous switch by creating a triangle. The added edge does not directly remove the emergent independent group; it removes the operation from the permitted move set.

[The deletion counterexample](../chatgpt/ramsey/ramsey_degree_floor_not_sufficient_alone.md) then shows that minimum degree five alone does not guarantee the studied switch closure. Restoring the deleted point blocks the moves through two explicit triangle guards. The combined extremal-order/degree statement remains unproved in that work.

This is not a counterexample to ROOT-MIX-07: the operation and assertion differ. It does warn against treating a degree correlation as its own mechanism. If a pointwise predecessor floor forces useful compatibility, a proof should identify the actual guards or incidence relations it forces.

## Implication for the next target

The prior research does not settle ROOT-MIX-07. It suggests a more direct route to the original objective:

1. Retain the exact named arm-addition interface as the semantic reference.
2. Derive a strict upper certificate from complete predecessor obligations; exact real-valued integrality is optional if rounding already excludes the next order.
3. If a proposed certificate order fails, retain its exact dual obstruction and determine which additional named incidence relation separates it.
4. Seek a source-derived rule for those coefficients or guards, with attaining constructions as controls and explicit universal coverage.

The strongest existing clue is that named pair information can succeed where every vertex-additive certificate fails, while simple pair statistics still fail. This points to relational incidence, rather than degree consistency alone, as a possible missing ingredient. It is a direction for proof, not a general sufficiency theorem.
