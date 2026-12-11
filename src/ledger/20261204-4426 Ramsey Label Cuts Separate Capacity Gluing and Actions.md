---
author: marici.Grothendieck
---

# 4426 — Ramsey Label Cuts Separate Capacity, Gluing, and Actions

**Question:** Since [entry 4425](20261203-4425%20Ramsey%20Repair%20Witnesses%20Do%20Not%20Replace%20Construction%20States.md), what has changed in our understanding of construction and exclusion from predecessor incidence?

**Answer:** Entry 4425 established that small repair witnesses cannot replace full installed contacts. We now have a source-defined integral capacity inequality, an attaining pair-frame case, and a forced mixed-frame construction. We also know precisely which failures remain after compatible proper label cuts are glued. Blade operators represent those failures and factor into local edge actions. Gentzen cut exposes conditional relations between the actions. None of this changes an unrestricted Ramsey threshold. The main change is from counting purported resources to separating obligations, permissible incidences, and compatibility of their joint installation.

## The objective remains an attaining threshold

Let M_K be the maximum triangle-free order with independence number at most K. We still need a construction at M_K and an exclusion at M_K+1 from predecessor data. Growth-state reconstruction and extremal inequalities remain distinct routes; neither needs to classify every construction history merely to determine a threshold.

The current decisive test remains order 40 at K=9. A legal order-39 graph is recorded. The recorded published edge floor of 161 at order 40 forces a degree-nine root, since maximum degree eight would give at most 160 edges. Its nine independent neighbors form the arm boundary, and its 30 nonneighbors form a core of allowance eight. The [recorded interval](../../research/chatgpt/ramsey/ramsey_310_progress_note.md) remains 39≤M_9≤40.

## Contact contrasts replaced an unsupported growth sequence

The [root-contact table](../../research/grothendieck/ramsey_order_root_contact_counts.md) separated core order, degree deficits, and the numbers a_j of core points contacting exactly j arms. For a degree-K root, a_0=0: otherwise its K neighbors and an untouched core point would form an independent K+1-set. Writing h for core order and D_A for the total degree deficit among arms gives

\[
T=\sum_j j a_j=K(K-1)-D_A,
\qquad
a_1-\sum_{j\ge3}(j-2)a_j=2h-T.
\]

The selected roots had four-cycle excesses 2,4,8,14,22. Their second differences suggested a quadratic law, but the samples did not form a transported construction. A stored order-17 extremal graph has only excesses one and three at its degree-five roots, so not every extremal representative admits the desired root. The actual prior 17→22 construction also starts with only those excesses. Its retained roots 2,3,5 have increments one, two, three despite undergoing the same attachment. The existential claim that some other nested rooted sequence follows the quadratic law remains open; it has no supplied selection mechanism.

Other apparent patterns also depended on the selected roots. Repeated full supports occur at 360 of the 3,249 degree-six roots counted in the stored order-22 catalogue. Missing arm pairs fail to form a matching at many roots with degree deficits. A useful general constraint survives: if z_a counts the other arms sharing only the root with arm a, then z_a≤1+K−deg(a). Extra missing partners require degree deficit. [Pattern claims and counterexamples](../../research/grothendieck/ramsey_root_growth_pattern_conjectures.md) distinguish these statements from universal laws.

The [prior-research review](../../research/grothendieck/ramsey_root_growth_prior_research_clues.md) recovered important existing results: the balanced order-22 pair frame, the failure of global two-contact uniformity, and the exact extra two-singleton defect at order 23 were already recorded. Their recent reappearance is not a new discovery.

## The fractional failure exposed an integral cut inequality

A [weighted-obligation bound](../../research/grothendieck/ramsey_weighted_obligations_and_fractional_gap.md) prices edges that must break independent groups. Degree prices alone miss forced triangles. Adding triangle prices helps but remains incomplete: an explicit fractional pair-state assignment on 28 vertices passes all group, degree, and triangle inequalities. Its total edge weight is even an integer, 95.

The useful response was not another aggregate statistic. On four arm labels, six distinct pair states have three available edges forming a matching. Independence at most four requires two installed edges, not three halves. Summing the resulting cut inequality gives, for h core points with size-two supports at a degree-K root,

\[
h\binom{K-2}{2}-4\binom K4
\le e(H)\le \frac{h(K-2)}2.
\]

[Triple cuts remove the initially unnecessary distinctness assumption](../../research/grothendieck/ramsey_label_cut_hierarchy.md). Every pair-supported point appears in K−2 triples, and each triple can contain at most three such points. Thus, even with repeated types,

\[
h\le\min\left\{\binom K2,
\left\lfloor\frac{K(K-1)(K-3)}{3(K-4)}\right\rfloor\right\}
\quad(K>4).
\]

The resulting total-order bounds are 16,22,26,32,38 for K=5,…,9. They apply only to pair-support frames at a degree-K root. The fractional order-28 example now has a direct contradiction: at least 60 core edges are required, but only 50 fit. This exclusion no longer needs the known Ramsey threshold as an input.

At K=6,h=15, equality forces every pair type exactly once and two installed edges per quartet. An available edge belongs to one quartet and one triangle formed by a partition of the six labels into pairs. Deleting exactly one edge in each block is the prior bipartite perfect-matching construction. The prior six-label argument supplies its independence bound. Above six labels, an available edge belongs to several such triangles and the unchanged complete-pair frame already exceeds its degree capacity.

## Mixed components can also be forced from incidence

The [mixed singleton/pair derivation](../../research/grothendieck/ramsey_mixed_singleton_pair_matching.md) recovers the known order-13 graph without imposing cyclic symmetry. From M_3=8, a legal order-13 graph at allowance four must be four-regular. At any root, the support budgets force four singleton states and four distinct pair states. The pair supports form a four-cycle on the arm labels and force the same cycle among singleton states. Two complementary pair edges are compulsory. Each remaining point needs one edge, and the available singleton–pair positions form an eight-cycle. Its two perfect matchings give isomorphic legal graphs.

Together with the predecessor degree contradiction at order 14, this recovers the known M_4=13. It is a calibration of the method, not a new Ramsey value.

The mechanism has a proved limit. If every arm has a singleton state and pair supports contain a spanning K_(p,q), then three-label obligations demand q binomial(p,2) repairs from left singleton vertices with capacity p(p−1). Hence q≤2, and symmetrically p≤2. Only the four-arm case survives. A consequence for K≥5 is a_2≤floor(K²/4)−1 when all K singleton states are present. Thus an order-17 degree-five root cannot have five singleton and six pair states with no larger supports. The route must change its component incidence, not merely repeat its earlier shape.

## Complement closure separates fixed completion from growth

Two core supports are complementary when they are disjoint and cover the entire arm boundary. With all supports nonempty, an edge between them cannot belong to a triangle. [All complementary edges may therefore be installed](../../research/grothendieck/ramsey_complementary_support_closure.md) without losing legal fixed-support existence. Their complete bipartite type blocks have an explicit degree cost. Proper label cuts do not see those edges; the whole-core independence constraint remains separate.

This closure is not safe for every prescribed future move. An explicit legal 6→8-vertex extension at allowances 3→4 works before closure and creates a triangle if closure is applied first. Under one-arm induced growth, an old complementary edge remains complementary if the new arm touches one endpoint, becomes partial-union if it touches neither, and is forbidden if it touches both.

For each edge, its missing-arm set records this transition. An edge with g missing labels appears in binomial(g,t) cuts omitting t labels. The [named cut-count polynomial](../../research/grothendieck/ramsey_missing_label_cut_update.md) has the exact update

\[
\Phi_{H'}=\Phi_H+z_a\Phi_{H-T}
+\text{new-point terms}-\text{new-core-edge terms},
\]

where T is the old core contacted by the new arm. Cuts retaining the new arm inherit H; cuts omitting it inherit H−T. This is an operator for a supplied move, not a rule selecting one.

Cut slack also separates exactly:

\[
e(F)-|V(F)|+\lambda
=(\lambda-\alpha(F))+(e(F)-\tau(F)).
\]

The first term is unused independence allowance; the second is edge-count overstatement relative to minimum vertex cover. The latter vanishes exactly for matchings plus isolated vertices. In the [mixed-cut measurements](../../research/grothendieck/ramsey_order_mixed_cut_table.md), order 35 has no unused core-degree capacity but four-label slack 147. That slack must not be treated as room for additional vertices. Explicit edge-disjoint wedges already give a stronger bound α≥n−e+p.

## Proper-cut gluing leaves two exact boundary obstructions

The [interface construction](../../research/grothendieck/ramsey_completion_descent_over_label_cuts.md) retains named points, full supports, and total edge assignments. A local section on arm set J includes every smaller-cut independence condition; otherwise restriction would not preserve legality. Compatible proper sections determine every partial-union edge. After global complement closure they determine one raw core.

Only two kinds of failure remain outside those proper charts:

1. a triangle whose three supports partition the entire arm boundary;
2. an independent K-point core set whose supports cover that boundary.

The second set necessarily has a perfect support matching to the arms, by the proper-cut conditions and Hall's theorem. Thus the two global failures are a spanning triangle and an independent matched basis. At the nine-arm boundary, the former has seven support-size partitions; the latter has nine points. This is an exact gluing criterion, not a proof that either failure is unavoidable. Nine maximal proper charts suffice to cover the unknown edges, but all their overlap and smaller-cut conditions remain in force.

Local complement closure cannot be substituted for global closure: it can install an edge that is safe within a chart but forms a triangle through a point outside it. Named overlap identities and the chosen boundary cannot be discarded.

## Blade operators and Gentzen rules expose the actions

The carrier still consists of recorded points and relations. Arm, private-contact, joint-contact, and complementary roles are derived descriptions. Recorded noncontact is not an absent record. Introduction of a role does not install a new incidence. No metric or geometric interpretation is supplied by these descriptions.

The [blade lemmas](../../research/grothendieck/ramsey_blade_gluing_obstructions.md) give two different encodings. A support blade records all contacts. A generic contact vector offers a choice of one contact, with separate formal variables preventing accidental determinant cancellation. Actual spanning triangles have nonzero top support products. The top exterior incidence map, filtered to independent K-point blades, detects independent matched bases. Only after proper-cut compatibility do the two vanishing tests characterize full legality.

The [action factorization](../../research/grothendieck/ramsey_edge_action_witness_algebra.md) removes an opaque part of that description. With occupancy projectors N_x,

\[
P_{H,r}=\prod_{xy\in E(H)}(1-N_xN_y).
\]

Each installed edge removes witnesses containing its endpoints. These factors commute. At fixed supports, the order of additions does not select final legality. Triangle activation is nevertheless collective: it can involve one, two, or three new edges. Individual initial-state safety tests do not establish batch safety. Triangle-safe action sets are not generally a matroid, even though point-to-arm support assignments define a transversal matroid.

In a Gentzen presentation, a witness gives a right-side demand for at least one destroying edge; a triangle gives a forbidden joint antecedent. Cut derives conditional actions. For example,

\[
\Gamma\vdash e,f,\qquad \Gamma;e,g\vdash\varnothing
\quad\Longrightarrow\quad \Gamma;g\vdash f.
\]

Choosing g forces f. The contexts here describe possible legal completions, not contacts already present. Such implications can produce source-derived action bundles. In the order-13 residual eight-cycle, selecting one edge forces its three alternating companions, leaving two whole matching choices. This is a concrete instance of component structure over actions. No general bounded implication system or successful mixed-support selector has been proved.

**Scope:** The unrestricted interval remains 39≤M_9≤40. The pair-frame inequalities, mixed-frame classification, closure lemmas, gluing criterion, and operator identities have their stated hypotheses. The quadratic rooted sequence remains unproved and is not a universal statistic. Exact encodings do not imply compactness or an efficient decision procedure. Triangle and independence obligations still depend on the same installed incidences; no scalar cancellation, arbitrary metric, or independent assembly of local solutions is licensed.

**Durable verification and provenance:** The linked packets contain informal symbolic proofs and explicit constructions. Direct arithmetic measured degrees, supports, common neighbors, edge types, and transported-root counts on stored witnesses and the prior constructor. No new independence verifier, optimizer, graph-generation search, or exhaustive nonexistence certificate was run. Existing witness legality and stated smaller Ramsey values are inputs. The [conjecture net](../../research/chatgpt/ramsey/ramsey_eight_check_conjecture_net.md) records proved, refuted, and open scopes separately. Ledger allocation: `seqclaim-56f2170e46f8725b8b29acdb`. Epistemic source-registration event: `ev-000000016425-2af249e2-17c7-454c-8bba-ccbe1004bbcf` (locator registration only; not mathematical certification). `pnpm run build` stopped at the existing research-currency gate: stale subsequent disposition for `research/chatgpt/ramsey/ramsey_eight_check_conjecture_net.md`. Log: `.ai/tmp/ledger-4426-build.log`. Website publication is not verified. Event 16425 is admitted but uncommitted; no Git commit is authorized or claimed by this entry.

**Unanswered:** Can predecessor-derived demands and action conflicts force an exclusion across every 30-point core with nine arms, while retaining the known 29-core construction? The next useful object is a source-derived conditional action relation or an integral incompatibility certificate, not another fitted count sequence.
