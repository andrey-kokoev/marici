# Three original coefficients determine the 1836-arrow network under fixed transport rules

## Question:

Can a small subset of the original arrows uniquely determine every other original coefficient? Could that count be a Ramsey number?

## Answer:

For the reconstruction class stated below, the minimum is exactly THREE original coefficient arrows. An exact replay recovered all 1836 typed arrows and coefficients in the stored proton manifest. This does not identify the count with R(3,12).

### 1. Fix the rules before counting the seed

The decoder knows:

- the four labelled tetrahedral coordinates and the two permutation generators;
- the twelve generated placements and their signed-permutation transports R_g;
- the three distinct stage types and their labelled coordinate ports;
- a common, full-support, rank-one Hermitian projector P on three coordinates;
- the operator laws

      L_gg=R_g P R_g^T, with zero off-diagonal blocks,
      G_gh=R_g R_h^T/12,
      N_gh=R_g P R_h^T/12.

P is UNKNOWN. The decoder is not given the triangle's cyclic eigenline, the assembled vector, any other coefficient, or the complete stored matrices. Candidate P values range over all full-support rank-one Hermitian projectors on three coordinates, not just the original cyclic selection.

This distinction is essential. If the original oriented geometry AND its cyclic eigenline rule are supplied, they already compute P, and no additional sampled coefficient arrows are needed. Neither count includes the information or cost of the supplied reconstruction rules.

The full stored manifest is used only to extract the declared seed and to check the reconstructed result. The reconstruction function receives only the three seed coefficients and uses the fixed transport data.

### 2. The seed consists of three actual arrows

All three start at raw/AB/x:

| Target | Coefficient |
|---|---|
| local/AB/x | 1/15 |
| local/AB/y | −1/30 − i sqrt(3)/10 |
| local/AB/z | 1/30 − i sqrt(3)/10 |

They form one column w=P e_x. Its pivot is p=P_xx=1/15. Rank one and Hermiticity give

    P = w w^dagger / p.

Thus all nine entries of the reference local block are determined. The fixed transports then recover all twelve local blocks, all alignment blocks, and all feedback blocks. In particular this recovers L, G, and N separately, not only their final composite.

The reconstructed supports are

    L: 108, G: 432, N: 1296, total: 1836.

Every endpoint and exact coefficient agrees with the existing manifest.

### 3. Why no two original coefficient arrows suffice in this class

Each transport R_g is a signed permutation. Therefore:

- each L coefficient is a known signed entry of P;
- each N coefficient is a known signed entry of P divided by twelve;
- each G coefficient is fixed independently of P.

Two original arrow values reveal at most two entries of P. We can construct a different admissible projector agreeing with any such pair.

If the observations involve at most one distinct off-diagonal pair, reverse the phase of a coordinate outside that pair. All diagonal entries and the observed off-diagonal entries stay unchanged. The projector changes and keeps full support.

Otherwise the observations specify two distinct off-diagonal pairs. On three coordinates these share an index a. Write s=P_aa. Keep the two off-diagonal entries in column a, but replace its diagonal entry by 1−s. Call this new column w'. Define

    Q = w' (w')^dagger / (1−s).

For the original projector, the off-diagonal squared moduli in this column sum to s(1−s). Hence ||w'||²=1−s. It follows that Q is a rank-one Hermitian projector of trace one. It has the same two observed off-diagonal entries, including their conjugates, and still has full support.

The original diagonal entries are 1/15, 7/15, and 7/15. None equals 1/2, so Q differs from P. This handles every pair of distinct off-diagonal observations. Repeated or conjugate observations provide no more information.

Thus no set of at most two original coefficients uniquely identifies the source in this reconstruction class. The three-arrow seed attains the lower bound.

### 4. Exact replay

Run:

    python research/grothendieck/check_proton_three_arrow_determination.py

The replay passed using rational arithmetic in Q(i sqrt(3)). It checked all 1836 reconstructed arrows against

    research/nima/results/twelve-triangle-1836-arrows.json

with SHA-256

    b9d6416fe3af3e7e85fcd1a9b8c48aa3e0ea142501368d726fc0601ea73b52ff.

It also checked explicit rival projectors for all nine single-entry observations and all 36 pairs of distinct reference-block entries. These checks use the displayed formulas; they do not perform a search for a minimum seed. The signed-permutation argument transfers the lower bound to observations anywhere in the original network.

The replay did not run upstream producer entrypoints or change shared manifests. The checker reports results to standard output.

### 5. Meaning of the result

| Task and fixed rules | Count |
|---|---:|
| Prune the existing network, retaining fixed weights and its return | 1836 arrows remain necessary |
| Implement only the same full endpoint map in the prior two-pass class | 72 arrows |
| Recover all original stages from sampled coefficients with the above transport/projector rules | 3 seed arrows |
| Generate the original stages with the cyclic eigenline rule also supplied | 0 additional sampled arrows |

These counts answer different questions. A three-arrow description is not a three-arrow execution of the original network. Exact reconstruction also does not remove the original intermediate operations or their observable outputs.

## Unanswered:

Can a source-derived two-color relation connect a different reconstruction invariant to R(3,12)? No such relation was established here. The natural fixed-transport determining-set test gives three, not a count in the stated Ramsey interval. A different rule set, preservation requirement, or cost measure must be stated as a new question, rather than introduced to force a numerical match.

Prior sources: `research/nima/monomial-projector-support-theorem.md`, `research/nima/twelve-triangle-positive-geometry.md`, `research/nima/twelve-triangle-net-minimality.md`, and `research/strominger/packet-stage-cost-comparison-v1.md`.
