# Prior research for PORT-PAIR-01

Update: the [subsequent symbolic attack](ramsey_port_pair_counterexample.md) refutes the conjecture inside its declared regular domain. The smaller-core-set risk occurs even though every inclusion-maximal independent set of the counterexample core is maximum. The missing conditions are Hall inequalities on subsets of those maximum groups. The review below records the clues before that attack.

## Question:

Which prior results support or challenge the claim that a signed pair certificate detects every impossible regular predecessor assembly?

## Answer:

This review used existing source files. No generator, optimizer, independence checker, or certificate search was run. Historical finite results retain their stated catalogue and verification assumptions.

### 1. Full legality uses more than maximum independent sets

Source: `research/chatgpt/ramsey/ramsey_circuit_cover_and_latent_mode_formation_2026-11-08.md`, sections 1–3 and 6.

The exact simultaneous-extension law needs all inclusion-maximal old independent sets, not only the largest ones. The star example shows how a smaller maximal set becomes the sole obstruction while the maximum-set matching passes. Larger Hall circuits can also be minimal obstructions.

These examples do not meet the declared regular-interface conditions of PORT-PAIR-01, so they do not refute it. They identify a specific burden of proof: regular source conditions must make the omitted smaller-set obstructions detectable by the stated certificate, or must ensure that some other legal completion exists. Merely showing that one selected tuple fails does not establish failure of all completions.

### 2. There is a regular, degree-balanced warning example

Source: `research/chatgpt/ramsey/ramsey_port_deficiency_and_compatibility.md`, sections 2–4.

The recorded core has 16 points, 33 edges, and independence number five. Six independent five-set ports satisfy every degree-cover equation. The full graph is triangle-free and six-regular, but has independence number eight. All Hall tests through size three pass. Four-point and five-point Hall tests fail.

This is not a counterexample to PORT-PAIR-01: the same core has a rank-five obstruction, and the later complete pair-certificate result covers it. It does show that degree balance and low-size Hall tests cannot replace the certificate's independent-five-set obligations. Pair-additive weights are not two-point legality tests.

### 3. A common coefficient-generation rule already exists, with limits

Source: `research/chatgpt/ramsey/ramsey_integer_coherence_generator_2026-11-09.md`.

A single integer recurrence on the disjointness graph produces verified strict certificates on all 39 recorded 33-edge residuals. The rule respects vertex relabeling and does not choose a separate rule for each catalogue class. Its worst recorded mass is 608956/102519, strictly below six.

This corrects an overly broad description of the remaining gap: a common generation rule for unrestricted nonnegative weights already exists. What is absent is a structural proof of its uniform success without the catalogue. The recurrence also does not prove that its output weights have the pair-additive form required by PORT-PAIR-01. Its parameters were chosen after finite experiments. It is a descent-based certificate-generation process; it was not run for this review.

The same source has a useful negative control: one 34-edge graph fails the fixed iteration bound although a fractional certificate exists. Thus failure of a generation rule is not proof that the certificate class fails. The 34-edge graphs are outside the current 33-edge six-port source condition.

The source also proves why regularity gives a square, symmetric disjointness matrix: the ports and the maximum-set witnesses have the same size. It does not prove certificate completeness.

### 4. A structural pair relation is available without a core catalogue

Source: `research/grothendieck/ramsey_order23_opposite_pairs.md`.

Under the hypothetical legal six-regular order-23 graph, nonedge codegrees are 1, 2, or 3. The number of codegree-three pairs is odd. If these pairs are joined when they are opposite sides of a square, the resulting graph has maximum degree two. Its odd cycles have length at least eleven.

This supplies a relation across roots that uses named pairs, not just degree histograms. But it leaves odd-order paths and long odd cycles. It is not an exclusion proof. It also depends on an assumed full legal graph; no translation to coefficients on the bare predecessor core has been established.

### 5. The moment alternative extends exactly to the new degree prices

Source theorem: `research/chatgpt/ramsey/ramsey_incidence_moment_duality_2026-11-09.md`, section 4.

The following is a new algebraic application of that theorem, not a recovered finite test.

Use the fixed domain of PORT-PAIR-01. Let F be the independent (K−1)-sets, D their disjointness matrix, P their independent-pair incidence matrix, and V the vertex-versus-set incidence matrix. Set b_x=K−deg_H(x).

There is NO strict certificate of the stated signed pair form if and only if there are vectors λ and η with

    λ≥0, sum λ=1, η≥0,
    K Vλ=b,
    P^T(KDλ+η)=P^T 1.

The first equation after nonnegativity retains exact vertex degree balance. The second retains pair moments, with nonnegative slack. It need not imply the pointwise inequality KDλ≤1.

To see the alternative, eliminate the minimum from the strict certificate. It asks for c,a with

    Pc≥0,
    (KD−J)Pc + (K V^T−1 b^T)a > 0

at every port coordinate. Apply the prior separation argument to this enlarged coefficient space. The free signed vector a forces K Vλ=b in the dual. The constrained pair vector gives the displayed moment equation. All matrices are rational, so a feasible dual has a rational witness.

A pointwise fractional port vector y with sum y=K, Vy=b, and Dy≤1 is a sufficient special case: choose λ=y/K and η=1−Dy. But the moment alternative can obstruct pair certificates even when no such pointwise vector exists.

This gives a precise test of the conjecture: a core with no legal completion and an exact degree-balanced pair-moment dual refutes it. A dual alone does not refute it, because a legal completion also supplies a dual.

## Unanswered:

Do the declared regular predecessor conditions force a legal completion whenever this degree-balanced pair-moment dual exists? That is the missing completeness claim. The prior sources do not prove it, and none of the reviewed counterexamples satisfies all conditions needed to refute it.

Two separate risks remain: a fractional-to-integer gap, and loss of smaller independent-set obligations. A proof must address both. A failed coefficient search, a bad selected port tuple, or a counterexample outside the regular source domain addresses neither by itself.
