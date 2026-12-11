# Diagnostic conjectures for capacity, compatibility, and proof structure

Parents: CAT-GATE, LEM-FRONT, LEM-PENT, GA-FILTER, HOM-ACT and HOL-ACT. Statements 02 and 04 remain deliberately strong, unproved diagnostic conjectures. Statement 01 has counterexamples for a complete clone-boundary type and for the explicitly defined unrestricted root candidate family in ROOT-MIX. Rounded and strengthened-domain variants remain open. These diagnostics are not dependencies of an established result. Statements 03 and 05 are refuted by explicit source constructions below. No new checker, optimizer, or search was run.

## Shared scope

Retain named boundary graphs, full contact assignments, actual realizing pieces, and the stated continuation type. For the capacity conjectures, F is the COMPLETE eligible predecessor-piece family at that type, not an arbitrary hand-selected subfamily. Its interior allowance and finite order bound come from the declared predecessor input. Each piece P has interior order q(P) and full response r(P)=(p(P),d(P)); interior constraints required by the type remain enforced. A target budget b is produced by an actual permitted partner and the requested allowance, not an arbitrary real vector.

The true capacity is c_F(b)=max{q(P):r(P)≤b}. Empty families and infeasible queries must be reported separately; they cannot serve as positive controls. All claims concern the same source family, budget, and operation scope on both sides.

## DIAG-CAP-01 — Realizer-mixture integrality (REFUTED; CANDIDATE DOMAIN EXPLICIT)

Conjecture: at every feasible source-derived budget, allowing convex mixtures of actual predecessor pieces does not increase capacity:

    max {Σ_P λ_P q(P): λ_P≥0, Σ_P λ_P=1, Σ_P λ_P r(P)≤b}
      = c_F(b).

The relaxation uses only actual pieces. It is stronger than an edge-weight or support-count relaxation that admits locally unrealized states. Equality would give a realized optimum at the requested budget and support a linear pricing route there. It would not make evaluating the source family easy.

A decisive refutation is a finite mixture with order strictly above a proved integral capacity at the same budget. [The complete clone-boundary family now supplies one](ramsey_realizer_mixture_gap.md): true interior capacity six versus mixture value 13/2. Two sealed copies give true total interior capacity twelve versus the integer mixture value thirteen. The actual partner supplies the budget in both cases. This refutes the general assertion across admitted types, not the narrower variant for the full family of unrestricted root attachments. A larger family may remove that particular gap. The subsequent [unrestricted root test](ramsey_unrestricted_root_mixture_counterexample.md) gives a separate counterexample: actual core capacity four versus exact mixture capacity 13/3 at K=d=3, with no support-pattern restriction. Its candidate predicates and a pointwise cross-root repair are stated explicitly. A mixture need not itself be a graph; actual local realization does not ensure global integral attainment.

## DIAG-CAP-02 — Small active-coordinate certificate (OPEN, high risk)

Let d=|B|. Conjecture: for every feasible source-derived capacity query, some at most d+1 conditional-independence coordinates, together with ALL named boundary-degree constraints, give the same capacity as the full profile constraints over F. Count the empty-boundary coordinate if retained.

This does not claim that the selected coordinates reconstruct the profile or remain sufficient under a different continuation. It is a query-specific upper-certificate claim.

A decisive refutation is a source family and budget for which every selection of at most d+1 independence coordinates admits an actual piece above the true capacity. Such a result would locate the difficulty in simultaneous boundary conditions, rather than in finding a better scalar statistic. Agreement of measurements on some sampled pieces cannot establish the conjecture.

## DIAG-CAP-03 — Legal alternating-cycle exchange (REFUTED)

Proposed conjecture: for a fixed named full-support assignment, mandatory core edges, and core degree vector, all legal completions are connected by toggles of SINGLE simple alternating even cycles, with every intermediate graph legal. This holds in the proved matching constructors, but not generally.

Use allowance five, five arms t,ac,ad,bc,bd, and five core points o,a,b,c,d. Give them supports

    o:{t}, a:{ac,ad}, b:{bc,bd}, c:{ac,bc}, d:{ad,bd}.

The available core edges are exactly oa,ob,oc,od,ab,cd. Their graph is two triangles sharing o, and has no simple even cycle. Fix the core degree vector (2,1,1,1,1), with no mandatory core edge.

There are exactly two fillings:

    H_1={oa,ob,cd}; H_2={ab,oc,od}.

The center must choose two leaves. A mixed choice leaves two unpaired leaves with overlapping supports, so only the two displayed choices fit the degree vector. Both cores are triangle-free and have independence three. Every independent core pair has at least two support labels, and every independent triple consists of three leaves, whose supports cover four labels. Thus every independent core group has at least its size in support labels. Joining it with uncontacted arms gives at most five points; root-containing sets have at most four. Both full rooted graphs are legal, of order eleven and independence five.

No simple even-cycle move is available at all. The two fillings require the coupled exchange around the six-edge closed trail o,a,b,o,c,d,o, which repeats the center. This is a source-derived failure of simple-cycle connectivity. It requires a larger move type, not a fractional mixture or a change of names. It does not refute every possible alternating-trail reconfiguration theorem.

## DIAG-CAP-04 — Bounded-width exclusion cores (OPEN, high risk)

Take the exact Boolean action clauses for a fixed named support frame: required independent-group destruction clauses, triangle-conflict clauses, and declared incidence constraints. Perform only sound unit propagation and simplification, retaining their provenance. A remaining clause set is unsatisfiable iff that frame has no completion.

Conjecture: whenever such a source-derived clause set is unsatisfiable, it has an unsatisfiable subfamily whose primal graph has treewidth at most |A|+1. The primal graph has actions as vertices, with all actions in one clause mutually adjacent. The clauses here are the resulting source clauses, not arbitrary consequences obtained by first proving the final contradiction.

An empty clause already has width zero. Otherwise the bound would permit conditional decomposition over interfaces without bounding the number of clauses. It is therefore not the previously refuted assertion that every obstruction has a bounded number of menus.

A decisive refutation needs a source-generated instance for which every unsatisfiable subfamily exceeds the claimed width. An arbitrary hard SAT instance is not enough without a source-realization theorem. A positive result would address exclusion structure, not automatically the construction side.

## DIAG-CAP-05 — Pair and full-boundary tests suffice for one pentagon plus matching components (REFUTED)

A restricted source counterexample already separates higher-order conditions from pair tests. Let K=6 and use six arms a,b,c,d,e,f. The core is one C_5 and three separate edges. On the three edges, bit 0 or 1 records the contacted endpoint. Give the arms these signatures and maximum independent cycle-contact types P_i={i,i+2} modulo five:

    a: 000, P_0
    b: 100, P_0
    c: 010, P_0
    d: 110, P_0
    e: 001, P_1
    f: 101, P_4.

There are no cross-component core edges. The graph is triangle-free, the core has independence five, and the root plus a maximum independent core set has size six. Every arm has five core contacts and degree six.

All pair tests pass. The six bit signatures are distinct, so any two arms cover both endpoints of at least one core edge. Their residual independence from the three edge components is at most two; the cycle contributes at most two. Together with the two arms this is at most six.

The full-boundary test also passes: both endpoints of each edge are contacted, and P_0∪P_1∪P_4 is the entire cycle. Single-arm tests pass because their residual core independence is five. Degree ceilings pass: each edge endpoint has at most four arm contacts and one core neighbor, while the cycle arm-contact multiplicities are 4,2,4,1,1, each at most four.

But S={a,b,c,d} fails. Those arms vary in only the first two bit positions, so one endpoint of the third edge remains available. All four choose P_0={0,2}; deleting those cycle contacts leaves independence two. Hence |S|+p_H(S)=4+1+2=7>6.

This is a source-derived higher-order obstruction even within a single-pentagon family. It does not refute the exact five-type criterion, which retains every arm-set coordinate, or CAP-PENT-01, which asserts the existence of a legal attaining assignment rather than legality of every assignment.

## Reading the diagnostic outcomes

- DIAG-CAP-01 separates linear price bounds from integer realization gaps even after unrealized local states are removed.
- DIAG-CAP-02 tests whether the upper proof can use a small set of boundary tests at the requested budget.
- DIAG-CAP-03 tests whether constructors can move among legal states by ordinary alternating exchanges.
- DIAG-CAP-04 tests whether an exclusion can decompose over narrow interfaces even when its obstruction family is large.
- DIAG-CAP-05 is a negative control: pairwise and full-boundary success do not remove intermediate obligations, even with simple actual predecessor components.

Do not substitute a nonzero invariant vector for a fixed named choice, homology for the full boundary profile, or a decomposable exterior summand for an admissible graph component. Those proposals already have failure controls. The next useful work is one proof or one source-derived counterexample for the open diagnostics, not a new general encoding or another fitted growth sequence.
