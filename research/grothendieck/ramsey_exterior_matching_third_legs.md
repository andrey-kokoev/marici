# GA-MATCH: third-leg conjectures and joint consequences

Family/tag: GA-MATCH. Parents are the proved claims in [the second batch](ramsey_exterior_matching_second_legs.md). The seven claims have now been adjudicated symbolically: GA-MATCH-23 and 25 are proved; 24, 26, 27, 28, and 29 are refuted. Proofs and explicit counterexamples follow each statement. Slot addition uses fresh independent incidence coefficients. A batch is a set of distinct named slot occurrences, even when their supports coincide. Core independence and names are retained.

## GA-MATCH-23 — Actual-arm ranks determine every fixed-K real-arm continuation

Parents: GA-MATCH-18,22. Status: **proved**.

**Proof.** For each independent T, append a new generic row supported on S. By GA-MATCH-03 its rank increases iff some v∈T∩S has r(T\{v})=r(T). Every queried deletion subset is independent, so the old rank profile determines the entire new profile. Iterate this update for the common support sequence. After c additions, use the common slack K−d−c and the same root bound to determine acceptance. Thus equal profiles yield equal verdicts, including when universal slack is consumed. Unlike GA-MATCH-19, the profile retains actual-arm ranks before adding universal slack.

Fix the same named triangle-free core H with α(H)≤K−1, and the same K and actual arm count d≤K. Suppose two actual-arm maps have equal ranks on every independent core subset. Then every common named sequence of independent supports, added as real arms without exceeding K arms, gives the same acceptance verdict in both states. Rank data here exclude the universal slots; their number is derived as K minus the current actual arm count.

Falsifier: equal input rank profiles and a common support sequence yielding opposite legality verdicts. The claim concerns fixed H and K, not arbitrary core edits.

## GA-MATCH-24 — Ranks on maximal independent core sets suffice for fixed-K real-arm continuation

Parents: GA-MATCH-15,18. Status: **refuted**.

**Counterexample.** Let H be the path u−v−w, K=3, d=2. Actual supports in state A are {u,w},{v}; in state B they are {u},{v}. The maximal independent sets are {u,w} and {v}; both states give rank one on each. Both current joins are legal with one universal slack slot. Append the same actual arm {u}, leaving no slack. In A, {u,w} has rank two and {v} rank one, so the join is legal. In B, w has rank zero: it and all three arms form an independent four-set. The two maximal-set ranks concealed the decisive singleton.

Under the same hypotheses as GA-MATCH-23, replace equality on all independent subsets by equality only on maximal independent subsets (maximal by inclusion, not merely maximum size). The conjecture asserts the same continuation verdicts, including the empty continuation.

Falsifier: two actual-arm maps with identical maximal-set ranks and different verdicts after the same continuation. This tests whether information on smaller subsets can be discarded.

## GA-MATCH-25 — At most χ(H)Δ independent-support slots always repair a slot state of maximum deficiency Δ

Parents: GA-MATCH-15,16. Status: **proved**.

**Proof.** Adding Δ universal slots repairs every independent T: its original matching has at most Δ unmatched vertices, each of which can use its own universal slot. Fix a proper coloring with χ(H) classes. Replace each universal slot by χ(H) distinct slots, one supported on each color class. Any matching that used a universal slot for v can instead use that slot's copy for the color of v. Different old universal slots have disjoint copies, so no collision is introduced. Each new support is independent. The same batch works for every T, even though the matching chosen for T may differ. For Δ=0 no slots are needed.

For a finite triangle-free core H and any fixed processed slot state, let Δ=max_T(|T|−rank F_T) over independent T. There is a batch of at most χ(H)Δ new slots, each supported on an independent set of H, after which every independent T is matchable. This is auxiliary repair, not real-arm growth at fixed K.

Candidate construction: replace each of Δ universal repair slots by one separate slot for each class of a proper coloring. Falsifier: a state requiring more legal slots than the asserted bound.

## GA-MATCH-26 — Pairwise compatibility of repair requirements implies a common legal repair when Δ=1

Parent: GA-MATCH-17. Status: **refuted**.

**Counterexample.** Let H=C₅ and start with one universal slot. Since α(H)=2, Δ=1. The deficient sets are exactly the independent pairs, and R(T)=T for each. Two such repair pairs that intersect can be hit by their common vertex. If they are disjoint, there is a nonedge between their endpoints: otherwise the four vertices would induce a square in C₅. Selecting that nonadjacent cross pair hits both legally. Hence every pair of requirements passes. But no independent support hits every independent pair. Such a support would be a vertex cover of the complement of C₅, which is another C₅ and needs at least three vertices; an independent support in H has at most two. Thus no single legal repair exists. This uses an auxiliary universal slot, explicitly permitted by the common definitions, not a claim that a whole C₅ is a legal arm support.

For a state with Δ=1, define R(T)={v∈T:rank F_(T\{v})=rank F_T} for each independent T with deficiency one. Assume every pair of these repair sets, permitting repetition, can be hit by a single independent support. Then one independent support hits every repair set and repairs the whole state.

Falsifier: a realizable deficiency-one state with pairwise compatible requirements and no global independent transversal. An arbitrary set system not arising from such a state is not enough.

## GA-MATCH-27 — Reduction in maximum deficiency is submodular in the added slot batch

Parents: GA-MATCH-15,16. Status: **refuted**.

**Counterexample.** Let H be the edge uv, with no old slots. Its independent nonempty sets are {u} and {v}, and Δ=1. Candidate slot a accepts only u and slot b accepts only v. Then b(∅)=b({a})=b({b})=0 but b({a,b})=1. Adding b has gain zero at the empty batch and gain one after a. Each fixed-set rank has diminishing returns, but maximizing deficiency across different sets destroys this property.

Fix H, the old slots, and a finite collection U of possible new named slots with independent supports. For A⊆U let Δ_A be the maximum deficiency after installing A, and put b(A)=Δ_empty−Δ_A. For A⊆B⊆U and u∈U\B, the conjecture asserts

    b(A∪{u})−b(A) ≥ b(B∪{u})−b(B).

Falsifier: an additional slot with a larger benefit after a larger batch. This concerns the maximum over independent sets, not the rank of one fixed set.

## GA-MATCH-28 — Component-local repair implies global repair even when slots are shared

Parents: GA-MATCH-15,22. Status: **refuted**.

**Counterexample.** Take H to be isolated vertices u,v and no old slots. Add one slot supported on {u,v}, which is independent. Each component's singleton matches that slot. The independent union {u,v} has rank one and is not matchable. This is the GA-MATCH-07 shared-resource obstruction stated as a repair claim.

Fix one slot assignment on a disconnected core H, and one batch of new independent supports. If every independent set contained in a single connected component is matchable after the batch, then every independent set of H is matchable. Slots and their incidences are the same in all component tests; component tests do not reserve disjoint slots.

Falsifier: an independent set spanning components that is not matchable although all component-local independent sets are matchable. Compare the first-batch nonadditivity counterexample GA-MATCH-07; no inference of independence between component tests is permitted.

## GA-MATCH-29 — Independent-capacity loss under base deletion is submodular

Parent: GA-MATCH-20. Status: **refuted**.

**Counterexample.** Let the bipartite base H be the edge uv, so α(H)=1. Then c(∅)=c({u})=c({v})=0, while c({u,v})=1. Deleting v has gain zero before u is deleted and gain one afterward. Thus the asserted diminishing-returns inequality fails even on a perfectly matched two-vertex base. By GA-MATCH-20, the first deletion loses one matching edge and gains no capacity; the second loses no further matching rank and gains one unit of capacity.

For a fixed finite bipartite base H define c(D)=α(H)−α(H−D). For A⊆B⊆V(H) and v∉B, the conjecture asserts

    c(A∪{v})−c(A) ≥ c(B∪{v})−c(B).

Falsifier: deleting v costs more independent capacity after the larger deletion. This claim concerns arbitrary deletion sets; restrictions imposed by a particular exterior-contact assignment would define a different claim.

## GA-MATCH-30 — The actual rank profile determines the minimum number of independent-support repair slots (proved)

Parents: GA-MATCH-23,25. Fix H and actual processed slots, with no universal slots hidden in F. Define τ_H(r) to be the least number of additional independent-support slots after which every independent T is matchable. Rank-profile equality is preserved by every named slot sequence by the proof of 23. The set of legal support choices depends only on H. Thus equal profiles have the same successful sequences and the same τ. Claim 25 ensures a successful finite sequence exists. This is auxiliary repair; it does not assert that adding those arms at fixed K repairs a previously illegal graph.

## GA-MATCH-31 — Minimum legal repair obeys Δ ≤ τ_H(r) ≤ χ(H)Δ, but Δ alone does not determine τ (proved)

Parents: GA-MATCH-16,25,30. Each row increases rank by at most one, proving the lower bound. The color-class construction proves the upper bound. Both ends are attained: edgeless H permits universal supports and gives τ=Δ; for H=K₂ with one empty slot, Δ=1, χ=2 and τ=2. On the same named H with the same number of old slots, change the old empty support to {u}. Δ remains one but τ becomes one (add {v}). Hence even Δ, χ(H), H, and slot count together do not determine τ.

The exact recurrence is τ(r)=0 if Δ=0, and otherwise τ(r)=1+min_S τ(U_S(r)), over independent supports S whose rank-profile update U_S changes r. Nonchanging supports can be deleted from a successful sequence. Every retained step increases at least one of the finitely many ranks and decreases none, so this recurrence is well-founded. This supplies an exact state-based optimization with a constructive upper bound, not a small-state or closed scalar formula.
