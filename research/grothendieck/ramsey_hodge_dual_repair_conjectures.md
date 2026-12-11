# GA-MATCH and GA-DUAL: repair obstructions and complementary descriptions

Parent packets: [generic matching](ramsey_generic_exterior_matching.md), [first batch](ramsey_exterior_matching_conjecture_family.md), [second batch](ramsey_exterior_matching_second_legs.md), [third batch](ramsey_exterior_matching_third_legs.md). The following entries formalize the two repair-cost conjectures and the eight dual questions. Statements that previously were questions are given explicit scope here. Hodge star requires a fixed ordered orthonormal basis and orientation. It complements coordinate subsets; it does not exchange existential and universal quantifiers.

## GA-MATCH-32 — Complete cross-contact shortages determine the minimum repair cost (refuted)

For a fixed bipartite core H and processed slot state, let δ(T)=|T|−rank F_T and Δ=max δ(T) over independent T. Define B=max(Δ, max[δ(X)+δ(Y)]), with the second maximum over disjoint nonempty independent X,Y having every cross edge in H. The conjecture is τ=B, where τ is the minimum number of additional independent-support slots needed for matching all independent sets.

B is a lower bound. Each new slot can increase rank on either X or Y by at most one, and an independent support cannot meet both shores of a complete cross-contact pair. The Δ bound is GA-MATCH-16.

**Counterexample and exact repair cost:** H=C₆, with no old slots. Let L={0,2,4}, R={1,3,5}, and D₀={0,3}, D₁={2,5}, D₂={4,1}. These five sets (L,R and the three D_i) are precisely the maximal independent sets. Δ=3. The cycle has no square, so every complete bipartite subgraph is an edge or a star of at most three vertices; hence B=3.

Three slots cannot suffice. Matching L and R requires each of the three supports to meet both shores. Every independent support meeting both shores is contained in one D_i. To cover all six vertices, the three supports must be the three distinct D_i. But each independent pair D_i then meets only one slot and cannot be matched. Four slots suffice: take L,D₀,D₁,D₂. Each shore triple meets at least three slots; each independent pair meets at least two, and each singleton meets a slot. Hall's conditions hold for every independent set. Thus τ=4>B=3.

## GA-MATCH-33 — Failures of GA-MATCH-32 have uniformly bounded induced witnesses (open)

There is an absolute constant b such that for every bipartite core and slot state with τ>B, some induced core on at most b vertices, with all old slots restricted to those vertices, also has τ>B (both quantities recomputed on that restriction). The C₆ counterexample does not prove or refute this universal bounded-witness statement. No infinite family of minimal counterexamples or universal bound is established here.

## GA-DUAL-01 — A forbidden independent blade is exactly a below-floor vertex-cover blade under Hodge star (proved)

For a graph on N named vertices, a coordinate blade e_T is independent iff the complementary set V\T is a vertex cover. Thus α(G)≤K iff every vertex cover has size at least N−K. Star sends an independent (K+1)-blade to a cover blade of grade N−K−1, up to sign. Complements of the circuit witnesses of GA-MATCH-01 therefore provide explicit below-floor covers of the joined graph.

## GA-DUAL-02 — Complementary slot blades retain exactly the unused-slot possibilities (proved)

For r≤q slots and a coordinate core blade e_T of grade r, write Λ^rF(e_T)=Σ_{|I|=r} det(F_{I,T})a_I. Star gives Σ_I ±det(F_{I,T})a_{Iᶜ}. With independent formal incidence coefficients, the nonzero coordinates index exactly the possible unused slot sets of matchings covering T. No cancellation occurs between different complementary basis blades. If r>q no covering matching exists. This is a bijective reindexing, not a reduction in state size.

## GA-DUAL-03 — A dependency blade contracted by new row covectors gives an exact surviving-obstruction criterion (proved)

Let W_T=ker F_T have dimension δ and nonzero top blade ω_T (the scalar 1 if δ=0). Restrict the new rows to W_T, obtaining covectors λ_i. Complete repair is equivalent to the existence of δ distinct rows with nonzero iterated contraction ι_{λ_iδ}…ι_{λ_i1}ω_T. The contraction is their determinant on W_T. If fewer than δ rows exist, or all these contractions vanish, a nonzero dependency survives. When more than δ rows exist, contracting all of them would always give zero and is not the correct criterion. This is the contraction form of GA-MATCH-15. The logical exclusion statement still quantifies over every legal batch; Hodge duality alone does not establish it.

## GA-DUAL-04 — Deficiency-one legal repair is equivalent to a vertex cover containing no repair set (proved)

For Δ=1, a support S is independent and meets every R(T) iff C=V(H)\S is a vertex cover and R(T) is not contained in C for every deficient T. This is the exact complement of GA-MATCH-17. It constructs one side from the other, without changing the problem's quantifiers or assuming that separate covers can be combined.

## GA-DUAL-05 — Residual capacity loss equals deleted vertices minus minimum-cover loss (proved)

For bipartite H, let κ(H) denote minimum vertex-cover size (not the repair cost τ). If D has size t, then α(H)−α(H−D)=t−[κ(H)−κ(H−D)]. This follows from α+κ=|V|; König also identifies κ with ν. It is the cover-side expression of GA-MATCH-20, not a new monotonicity claim. No submodularity follows: K₂ refutes that in GA-MATCH-29.

## GA-DUAL-06 — Rank data indexed only by minimal vertex covers suffice for all fixed-K real-arm continuations (refuted)

Use complements to index the ranks: C maps to rank F_(V\C). Restrict to inclusion-minimal covers. These correspond exactly to maximal independent sets, so GA-MATCH-24 applies. Explicitly, H=u−v−w with K=3,d=2; old supports ({u,w},{v}) and ({u},{v}) have the same such ranks. Appending {u} gives different verdicts. Full cover indexing is equivalent to the full independent-set profile; minimal-cover indexing loses information.

## GA-DUAL-07 — Minimum repair cost is attained using only complements of inclusion-minimal vertex covers (proved)

Every independent support can be enlarged to a maximal independent support. Adding accepting incidences cannot destroy a matching, and the enlarged support stays independent. Thus any optimal repair can be replaced, slot by slot, by supports that are complements of inclusion-minimal vertex covers, without increasing slot count. The reverse inequality follows because these supports are among all independent supports. This is a restriction on the construction choices, not permission to discard rank tests as in GA-DUAL-06. If 'minimal' is replaced by 'minimum cardinality', the statement is false: in a three-vertex star the unique maximum independent set consists of the leaves, and slots on it can never accept the center.

## GA-DUAL-08 — Fractional obstruction weights attain the integer minimum repair cost on bipartite cores (refuted)

This is one precise candidate for the previously requested cover-side min–max theorem, not a denial of every possible min–max theorem. For each independent support S choose an integer multiplicity z_S≥0. Let h_old(T) be the number of old slots meeting T, including any universal slots. Hall's theorem gives the exact integer repair program

    minimize Σ_S z_S
    subject to Σ_{S:S∩T≠∅} z_S ≥ |T|−h_old(T) for every independent T.

Its optimum is τ. The LP relaxation has nonnegative dual weights y_T, constrained by Σ_{T:T∩S≠∅} y_T≤1 for every independent support S, and objective Σ_T (|T|−h_old(T))y_T. The conjecture asserts equality between this fractional optimum and τ for bipartite H.

**Counterexample:** use the C₆ state from GA-MATCH-32. Its integer optimum is four. Fractionally, give L,R weight 3/5 each and each D_i weight 4/5, for total 18/5. A shore triple meets weight 3; a same-shore pair meets 11/5; a mixed independent pair D_i meets 2; and a singleton meets 7/5. Thus all constraints hold. For the dual, give each shore triple weight 2/5 and each D_i weight 1/5. Every maximal independent support meets total dual weight one: a shore meets its own triple and all three pairs, and D_i meets both triples and itself. Smaller supports cannot meet more. The dual objective is 2·3·(2/5)+3·2·(1/5)=18/5. Hence the fractional optimum is exactly 18/5<4.

The shared-assignment obstruction survives even after all fractional constraints are imposed. This gives an explicit integrality gap, not merely an insufficient selection of pairwise tests.
