# Categorical acceptance contract for predecessor composition

Parents: ROUTE-EXTREMAL, ROUTE-GROWTH, CAT-CUT, LEM-CAP-COMP and LEM-FRONT. This is a symbolic proof contract. It introduces no graph checker, search, or automatic proof-discovery claim. Its purpose is to prevent promotion across different scopes while making declared success and refutation conditions decisive.

## CAT-GATE-01 — Root coverage must include every source branch

Let G be a named triangle-free graph of order n with α(G)≤K, and select any root v. Record A=N(v), d=|A|≤K, H=G−({v}∪A), and each full support S_x=N_G(x)∩A. Then α(H)≤K−1. Every edge of H has disjoint endpoint supports.

Conversely, take a named root, d independent named arms, a named triangle-free predecessor core H of allowance K−1, and full supports S_x⊆A. Install exactly those arm contacts and the recorded core edges, with no root-core edges. The result is legal exactly when core edges have disjoint endpoint supports and

    α(H[X_J])≤K−d+|J| for every J⊆A,
    X_J={x:S_x⊆J}.

Proof: an independent core group Y can join precisely the arms outside its support union. The displayed inequalities bound all such groups together with those arms. Root-containing groups are bounded separately by α(H)≤K−1. All triangle types are excluded by the stated incidence conditions. The reverse implications follow by selecting independent groups in each cut.

Recording and reconstructing are inverse on these named rooted data. Equivalently, they give an equivalence of the corresponding groupoids with label-preserving isomorphisms. Forgetting the selected root covers every unrooted legal graph.

This is a coverage theorem, not a compact constructor. An exclusion for a fixed support assignment, a fixed core, or only degree-K roots is not universal unless the omitted branches are separately excluded. Empty supports must remain available when d<K unless a source theorem excludes them. When d=K, the J=∅ condition forces their absence.

## CAT-GATE-02 — Compatibility is a pullback of REALIZERS

Fix the sealed composition type from LEM-CAP-COMP, including the named boundary graph and disjoint interior namespaces. Let W_i be the actual realizing pieces and let ρ_i:W_i→S_i record their boundary response. Let R_K⊆S_L×S_R be the proved compatibility relation.

The accepted assembly domain is

    W_LR=(W_L×W_R) ×_(S_L×S_R) R_K.

An object of this pullback includes actual pieces, their recorded states, and a compatible pair of states. The gluing construction maps every such object to a legal assembly. Conversely every assembly of this declared type supplies such an object.

A point in an enlarged numerical state space is not an object of W_LR unless its realization fibers are inhabited. An abstract compatibility calculation therefore cannot silently supply a construction. Likewise, this pullback covers only the declared assembly type; broader coverage requires CAT-GATE-01 or another explicit theorem.

## CAT-GATE-03 — Existential image and universal coverage are separate gates

For an actual response map ρ:W→S, direct image and inverse image satisfy

    ρ_!(C)⊆U iff C⊆ρ^*(U).

Thus proving that an abstract set U contains every actual response is a universal coverage obligation. A certified empty upper set excludes actual realizers. A nonempty upper set does not prove that any realizer exists.

For lower information, retain a realizer for each asserted state or value. Such witnesses give construction claims. For upper information, supply a proof covering every member of the declared source family. Both kinds of evidence can compose as in LEM-FRONT-04. Neither can be substituted for the other.

The acceptance condition for a sharp capacity at a budget is an attained lower value equal to a certified upper value over the SAME family and operation type. Matching numerical values from different scopes do not close the gate.

## CAT-GATE-04 — Refutation uses an admitted distinguishing context

A reduced interface is claimed adequate only for its declared continuation operations. If two realizing pieces have the same retained data but an admitted continuation is legal for one and illegal for the other, that adequacy claim is false.

If the continuation changes a fixed boundary graph or contacts a sealed interior, it is outside the sealed-composition theorem. This is not a counterexample to that theorem, but it does refute any broader adequacy claim that had admitted that operation. The operation type must be fixed before the test, not narrowed afterward to avoid a counterexample.

Specific decisive failures include:

- a covered legal assembly above a claimed upper bound;
- a legal source candidate omitted by a claimed universal source decomposition;
- a compatible abstract state without a realizing lift, when attainment was asserted for every such state;
- an admitted continuation distinguishing two supposedly interchangeable states.

Failure to find a constructor or proof is not itself any of these refutations. A counterexample can refute a sufficient classifier or a proposed state without refuting the original Ramsey objective.

## CAT-GATE-05 — Threshold completion and mechanism completion are different claims

The threshold claim M_K=n requires an actual legal graph of order n and a proof that every eligible order-(n+1) source is impossible. Triangle-freeness and the independence cap are hereditary under induced deletion, so exclusion at n+1 excludes every larger order.

Once those conditions are met, the threshold is established. No further unstated aesthetic, computational, or categorical condition may be added to withhold that conclusion.

A claim to a new predecessor-composition mechanism has additional declared requirements: source coverage, sound composition, retention of attaining realizers, and a proof that the relevant bounds follow from the stated predecessor inputs. Establishing a numerical threshold by another route need not establish this mechanism. Conversely, proving the composition machinery alone does not establish a threshold.

An unexpected valid proof is a success, not an accident to exclude. What must be prevented is accidental promotion of a scoped result, an abstract state, or a failed search into a stronger theorem.

## CAT-GATE-06 — A closed answer contract, not an assumed topological boundary

For a fixed allowance K and an explicitly declared predecessor packet P_(<K), the answer is a proof-relevant record containing:

1. an integer n and an actual named graph G on n vertices;
2. a proof that G is triangle-free with independence at most K;
3. a proof excluding every graph of order n+1 with those properties;
4. for a claimed predecessor-composition mechanism, an explicit derivation of these claims from P_(<K), the declared source coverage, and proved construction/upper-bound rules.

The same K, n, legality predicate, source scope, and operation types must be used throughout. Any capacity evaluation invoked as a decisive value must have the required realization and upper-bound evidence; an unevaluated optimization oracle does not complete the record. Hypotheses outside P_(<K) must be stated and justified rather than silently introduced. A uniform mechanism claim requires a rule producing this record for each admissible K, with stated base cases; one completed instance does not establish the uniform rule.

This closes the logical specification: scope, endpoints, evidence types, and allowed dependency claims are explicit. It is not yet a cycle in a chain complex or the boundary of a simplex. No topological filling theorem follows merely from calling the specification a surface. Classical Ramsey finiteness ensures that a threshold exists at each K; it does not supply the requested sharp predecessor-composition derivation.

No efficiency or bounded-frontier guarantee is silently included. If such a property is claimed, it needs a separate quantitative statement and proof. Conversely, a fully justified threshold cannot be rejected merely because its proof was unexpected.

## CAT-GATE-07 — Inside-out evaluation is an exact inverse-image problem

For an admitted deterministic assembly map g_L with left piece L fixed, and a target set T of acceptable completed carriers, the exact right-piece requirement is g_L^*(T), the inverse image. The direct-image/inverse-image adjunction is

    g_L!(C)⊆T iff C⊆g_L^*(T).

This is a weakest-precondition operation, not an existence theorem. It computes which supplied right pieces would meet the target and can expose an empty admissible preimage. It does not create a right piece.

For sealed response composition, let r_L=(p_L,d_L), q_L be the left interior order, and b_K the full admissibility budget. To obtain a legal assembly of order at least N, the right piece must satisfy exactly

    r_R≤b_K−r_L,
    q_R≥N−|B|−q_L.

Negative remaining budget rules out this branch. For a nonnegative remaining budget, a certified right-family upper capacity below the required order excludes the branch; a realized right piece meeting the requirement constructs an assembly. Equality cases must retain the realizing piece. Excluding the entire assembly family requires ruling out every covered left choice, not just a selected one. For an exact-order construction, use equality of the two interior orders with N−|B| rather than the displayed lower bound.

Hodge inversion of the finite action space provides a different, representation-level reversal: Π_dual=star Π star^(-1). The two operators have the same rank, and one vanishes iff the other does. It exchanges installed and omitted action descriptions without proving that a filler exists. Sequent duality similarly reverses polarities while preserving the transformed problem. A change from existential choice of a compatible partner to compatibility with every partner would change the task, not invert it.

## Current status and next obligation

The root decomposition supplies universal structural coverage, and the sealed-profile pullback has an exact gluing theorem. Bounds propagate through its typed composition. No theorem yet supplies the required sharp upper estimate over every predecessor core and every eligible boundary attachment, with an attaining lower construction.

The next declared hit is therefore: provide such bounds at the same requested budget and source scope, and show that they meet. That would close the stated capacity claim. If it includes universal root coverage and the next-order exclusion, it closes the threshold claim as well. The contract specifies how to accept or refute supplied evidence; it does not promise an automatic discovery procedure.
