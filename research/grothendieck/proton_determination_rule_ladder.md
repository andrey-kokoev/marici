# Determining the 1836 arrows under stronger and weaker prior rules

## Question:

How does the number of original coefficient samples change when the decoder receives more or fewer rules?

## Answer:

Eight explicit reconstruction contracts reproduce every typed endpoint and coefficient in the native 1836-arrow manifest. The counts are 0, 2, 3, 5, 9, 36, 60, and 108. The changed counts reflect different supplied information. They are not eight estimates of one invariant, and they do not supply a Ramsey correspondence.

### Shared conditions and cost unit

The labelled tetrahedral geometry, transports R_g, stage names, coordinate labels, and block support layout remain fixed. G is the known alignment operator with blocks R_g R_h^T/12. L is block-diagonal. N=GL is always derived rather than separately supplied. The decoder must recover L, G, and N individually, not just their final composite.

A sample is one ORIGINAL nonzero coefficient arrow with its fixed source and target. Its exact complex value counts as one sample. We do not count bits, arithmetic steps, arbitrary linear measurements, or encoded programs. The information in the rules is stated but not charged as sampled arrows.

When shared transport is imposed, L_gg=R_g P R_g^T for one unknown local matrix P. Otherwise the twelve local blocks P_g are independent. In the independent case, N need not be a Hermitian projector and L need not commute with G. These are deliberate relaxations of the candidate class, not claims about new valid proton models.

### Results

| Information supplied to the decoder | Remaining samples | Reconstruction |
|---|---:|---|
| Original cyclic eigenline rule and transports | 0 | Generate the selected projector directly from geometry |
| Shared rank-one projector, with P_xx=1/15 also known | 2 | Two off-diagonal entries complete its known-pivot column |
| Shared full-support rank-one Hermitian projector | 3 | One full column determines the projector |
| Shared Hermitian trace-one matrix, without positivity or idempotence | 5 | Three off-diagonal entries and two diagonal entries |
| Shared arbitrary complex 3-by-3 matrix | 9 | All entries of the reference block |
| Twelve independent full-support rank-one Hermitian projectors | 36 | Three entries per block |
| Twelve independent Hermitian trace-one matrices, without positivity or idempotence | 60 | Five entries per block |
| Twelve independent arbitrary complex 3-by-3 matrices | 108 | Nine entries per block |

For all eight rows, the sampled native coefficients reconstruct the SAME original 1836-arrow object. The larger classes also allow other objects; extra samples distinguish the native object from those rivals.

### Why these are determining-set minima in the stated classes

For the rank-one shared case, the prior three-arrow proof gives sufficiency and a rival for every two-entry observation. The original diagonal entries are 1/15, 7/15, 7/15, so the two-off-diagonal ambiguity is not a degenerate equal-root case.

If P_xx is supplied, two off-diagonal entries in its column suffice. One original coefficient cannot fix both remaining relative phases: rephasing an axis outside the observed off-diagonal pair preserves the known diagonal and the observation. Thus two are necessary in that contract.

A Hermitian trace-one matrix has three independent complex off-diagonal pairs and two independent real diagonal parameters. Each off-diagonal pair must be observed, since an unobserved pair can vary while preserving Hermiticity and trace. At least two diagonals must also be observed. Five entries are necessary and sufficient. This lower bound does NOT assume positivity; positive semidefiniteness would define a different class and can provide extra information at a rank-one boundary.

An arbitrary complex 3-by-3 matrix needs all nine entries: any omitted entry can vary independently.

For independent local blocks the counts add over twelve blocks. In particular, each block in the native target is a transported copy of the original projector and has the same nondegenerate diagonal values up to permutation.

These lower bounds cover samples from ANY native stage, not just the chosen local seeds. G contains no unknown local information. Since each R_g R_h^T is a signed permutation, an entry of N_gh=(R_g R_h^T P_h)/12 gives only one signed, scaled entry of the local block P_h. It does not combine unknown entries or provide information about several independent blocks at once. The same single-entry property holds for shared transported blocks.

If all coefficient relations, including N=GL and the known G coefficients, are removed while the 1836 support locations are fixed, all 1836 values must be supplied. That final statement is an elementary independent-parameter bound, not a ninth replayed model.

### Important result: commutation restores shared transport

With the fixed G above, suppose the independent local blocks are required to obey LG=GL. Comparing block (g,h) gives

    P_g R_g R_h^T = R_g R_h^T P_h.

Multiplying on the left by R_g^T and on the right by R_h gives

    R_g^T P_g R_g = R_h^T P_h R_h.

Thus there is one shared local matrix P. If all local blocks are rank-one Hermitian projectors, the problem returns to the three-sample class.

Consequently, the 36-sample row cannot retain all original coherence rules while merely pretending that covariance is unknown. Commutation already implies covariance for this fixed alignment operator.

The checker includes a fixed counterexample: rephase one coordinate in only the AB local block. Each local block is still a full-support rank-one projector, but global commutation fails. This exposes the precise rule relaxed in the larger local class.

### Verification

Run:

    python research/grothendieck/check_proton_determination_ladder.py

All eight reconstructed dictionaries matched all 1836 native endpoints and exact coefficients. The arithmetic is rational in Q(i sqrt(3)). The one-block commutation counterexample also passed. No optimizer or graph search was used. Shared manifests and upstream producers were not changed.

Source manifest:

    research/nima/results/twelve-triangle-1836-arrows.json

SHA-256:

    b9d6416fe3af3e7e85fcd1a9b8c48aa3e0ea142501368d726fc0601ea73b52ff

Predecessor: `research/grothendieck/proton_three_arrow_determination.md`.

## Unanswered:

Which prior rules can themselves be derived from a Ramsey incidence system? The present ladder makes the information trade-off explicit, but no row derives a two-color comparison graph or a Ramsey threshold. A useful next problem is to stop supplying the alignment action and derive it from retained composition tests while keeping full stage recovery. Its sample count has not been determined here.
