---
author: marici.Grothendieck
---

# 4425 — Ramsey Repair Witnesses Do Not Replace Construction States

**Question:** Since [entry 4424](20261203-4424%20Named%20Ramsey%20Blades%20Recover%20Parents%20While%20Unmarked%20Traces%20Pool%20Moves.md), what can we now construct or exclude from predecessor data, and what information must survive the construction?

**Answer:** Entry 4424 showed that equal child counts can hide different named deletion responses. We now have stronger distinctions: equal complete current choice sets can hide different next-step legality; tiny local repair certificates can require arbitrarily large joint obstruction families; and retaining only those certificates can destroy an extremal construction. There are also exact positive results: a switch-point construction attains the entire path-core family boundary, generic exterior maps implement the existing matching state, and a base-defined repair-pair capacity gives a uniform upper bound. None gives a new unrestricted Ramsey threshold.

## The objective and the two routes

Let M_K be the largest triangle-free order with independence number at most K. The objective requires a construction at M_K and exclusion of every graph at M_K+1. K bounds independent-set size, not total order.

The [working conjecture net](../../research/chatgpt/ramsey/ramsey_eight_check_conjecture_net.md) now separates two peer claims. `ROUTE-GROWTH` seeks a predecessor state and update law that determine the first empty construction layer. `ROUTE-EXTREMAL` seeks a universal exterior bound and an attaining construction without reproducing every growth history. Failure of a proposed state compression does not refute the extremal route.

Two inputs were recovered from earlier work, not proved for the first time here. [Entry 4418](20261202-4418%20Extremal%20Triangle-Free%20Ramsey%20Carriers%20Have%20Two%20Matched%20Shores.md) proves that every maximum-order graph has two disjoint independent K-sets with a perfect matching between them. If E_K is the maximum compatible exterior size over these bases, M_K=2K+E_K. [Entry 4415](20261201-4415%20Matchable%20Sets%20Preserve%20Named%20Ramsey%20Finishes.md) already gives an exact matchable-set update and a finite predecessor-based recovery of the 17/18 boundary. A tree of only recent special families omitted both facts.

## An exact family construction, not a guessed growth pattern

For a root with d≥2 independent arms and nonneighbor path P_n, the least possible independence number is

\[
K_d(n)=\max\{d,1+\lceil n/2\rceil\}.
\]

The [critical seed](../../research/grothendieck/ramsey_path_core_switch_seeds.md) orders path pairs L_j,R_j and gives arm i the left endpoints through i and the right endpoints afterward. No arm contacts consecutive path vertices. Each independent path set blocks at least as many distinct arms as its size. Endpoint deletion and tail addition attain the formula at every n. The exact family maximum is 3K−1. Successive critical seeds are induced subgraphs of one another.

The full net records this as `THR-08`. `THR-10` supplies a different construction for square-free matched bipartite cores. `THR-11` settles the critical even-cycle case: the square fails and every longer even cycle succeeds. Thus the switch order is sufficient, not necessary. A square plus a separate edge also defeats the first proposed shore classifier: arms can serve both components at once. None of these family exclusions has order-wide scope.

## What the geometric algebra now does

Hestenes–Sobczyk's treatment of outermorphisms and minors (printed p.66, PDF p.84) supplies an exact representation of the earlier matching interface. Give each permitted slot–vertex incidence a separate formal coefficient. A coordinate blade has a nonzero exterior image exactly when its vertices match to distinct slots. Separate coefficients matter: setting them all to one can cancel a genuine matching.

The [first](../../research/grothendieck/ramsey_exterior_matching_conjecture_family.md), [second](../../research/grothendieck/ramsey_exterior_matching_second_legs.md), and [third](../../research/grothendieck/ramsey_exterior_matching_third_legs.md) `GA-MATCH` batches distinguish three claims:

- A minimal dependent independent-set blade decodes to a forbidden independent set. With the correct slack slots, maximum deficiency equals max(0,α(G)−K).
- The full rank profile of actual arms on independent core subsets determines subsequent named arm updates. Ranks only on maximal independent sets do not. Hidden universal slack cannot be treated as an actual arm when the arm budget changes.
- If Δ is the maximum deficiency, auxiliary repair cost τ satisfies Δ≤τ≤χ(H)Δ. Color classes give the upper-bound construction. This is not permission to add τ graph vertices at fixed K.

The [dual batch](../../research/grothendieck/ramsey_hodge_dual_repair_conjectures.md) separates construction choices from observations. Complements of inclusion-minimal vertex covers suffice as repair supports, but ranks indexed only by those covers do not suffice as a state. On the six-cycle, repair cost is four while the exact fractional optimum is 18/5. Fractional equality fails; equality after rounding remains open. No conjecture about that rounding is required for the exterior criterion below.

## Small certificates do not give bounded joint obstructions

For an existing exterior Q, a new vertex chooses base contacts A and exterior contacts B. Their union must be independent. For each independent J⊆Q−B, form H_J=H−N_H(J). Only groups with |J|+α(H_J)=K are tight and need repair. A must hit every maximum independent set of each such residual, using the same contacts throughout.

The [repair-menu theorem](../../research/grothendieck/ramsey_tight_residual_repair_menus.md) uses the earlier minimum-cover argument to show that each residual repair has a singleton or pair certificate. Duplicate menus and single-menu implications can be removed exactly. Selecting one compatible certificate per menu is exact; menus with at most two choices reduce to binary clauses. A two-contact certificate is not the same as a two-choice menu.

Two restrictions on this compression are now proved in the [next menu batch](../../research/grothendieck/ramsey_certificate_choice_wave.md):

1. There is no absolute bound on the number of source-generated menus needed to expose incompatibility. Crown bases with triangle-free exteriors of small independence ratio give legal sources where every bounded subcollection passes and the whole system fails. This is a symbolic infinite-family argument, not a scan.
2. Two legal eight-cycle-base sources have exactly the same successful supports for the current addition, yet a subsequent common move is legal in one and creates a triangle in the other. The hidden contact is z–5. This refutes closure of the reduced current decision interface, not `THR-20`, whose richer residual-indexed menus distinguish the sources.

## A concrete extremal bound, and why its witnesses cannot construct the optimum

For a matched base H, set b_v=K−deg_H(v). Every exterior vertex's base support contains a two-contact repair witness: a nonadjacent cross-shore pair whose deletion lowers α(H). Select one witness per exterior vertex. Their endpoint multiplicities cannot exceed b_v. Hence exterior size is bounded by B(H), the maximum repair-pair multiset fitting these capacities. Bipartite max flow identifies B(H) with a minimum weighted vertex cover of the repair graph. This is [EXTREMAL-10](../../research/grothendieck/ramsey_extremal_pair_capacity.md), a bound over every exterior for a specified base, and over all bases after maximizing B(H).

Attainment is false. For C₆ at K=3, B(H)=3 but only two exterior vertices fit: three distinct pair supports force all three exterior edges, making a triangle. Saturation plus pair tests also fails: the four-index crown with four independent diagonal-support vertices passes singleton, pair, and full-group tests, but each triple leaves a forbidden independent five-set.

Most importantly, a witness pair cannot generally replace the full installed support. The [explicit circulant on 13 vertices](../../research/grothendieck/ramsey_support_witness_and_exterior_edges.md), with differences ±1,±5, has α=4. Its matched eight-vertex base has ten edges, and its five exterior supports supply twelve cross contacts. Reducing all supports to pairs leaves only ten cross contacts. Every legal graph at this order must be 4-regular, using the smaller threshold R(3,4)=9. Some base degree would therefore be too small, regardless of any redesign of the exterior edges. The witness suffices for the upper-bound argument, not for construction.

## What is still open

The [extremal balance branch](../../research/grothendieck/ramsey_extremal_balance_second_wave.md) has one useful positive result: every vertex of an extremal graph belongs to a maximum independent set, or a nonadjacent twin could be added. Consequently tight exterior groups cover every exterior vertex at every base. This does not prove a balanced weighting. A legal source with two six-cycle base components has only the nonempty tight groups {u,v} and {u,w}; it is unbalanced but extendible, so it does not refute the stronger nonextendibility or extremality claims.

**Scope:** No unrestricted Ramsey bound changed. The recorded 39≤M₉≤40 interval remains unchanged by this work. Exact finite formulations, proved family criteria, and constructive lower bounds are not general threshold laws. The conjecture net distinguishes open claims, proved claims, refuted classifiers, and the vacuous same-order extremality claim that was retired. A failed specific support or base does not exclude an order.

**Durable verification:** The linked packets contain symbolic proofs, explicit contact assignments, and counterexamples. Source tools were used to search PDFs; no new graph checker, optimizer, or certificate generation was run for these arguments. Ledger allocation: `seqclaim-ded2d312e6d8cb9fc780a7ef`. Epistemic source-registration event: `ev-000000016424-9ce6771b-4ab7-4e11-894f-69df360c98ed` (locator only). `pnpm run build` stopped at the research-currency gate: stale subsequent disposition for `research/chatgpt/ramsey/ramsey_eight_check_conjecture_net.md`. Log: `.ai/tmp/ledger-4425-build.log`. Website publication is not verified; this gate is not mathematical verification. No Git commit was made.

**Unanswered:** Can a predecessor-defined capacity rule retain the effect of full supports and their joint exterior-edge obligations, while still yielding an upper bound attained by a construction? The repair-pair rule now supplies a concrete starting bound and explicit reasons why its sufficiency fails.
