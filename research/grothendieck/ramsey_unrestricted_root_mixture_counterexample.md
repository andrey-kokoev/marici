# Unrestricted root mixtures: a precise conjecture and its first counterexample

Parents: DIAG-CAP-01, CAT-GATE, CAP-BIP, LIFT-03 and MIX-GAP. Symbolic proofs only; no checker, optimizer, or graph search was run. The Ramsey value used as a calibration is classical, not a new threshold.

## ROOT-MIX-01 — Canonical unrestricted root-integrality conjecture (REFUTED)

For K≥1 and 0≤d≤K, fix a named root v and d independent named arms A. Let F_(K,d) contain EVERY candidate obtained from:

- any named triangle-free core H with α(H)≤K−1, including every order up to the predecessor maximum M_(K−1);
- any full support assignment S_x⊆A for its points;
- the recorded core edges, root-arm edges, and exactly those support contacts.

Require the resulting candidate to be triangle-free and have maximum degree at most K. At d=K, require nonempty core supports; this is a necessary zero-cut condition. No symmetry, twin, support-size, or core-component restriction is imposed. Use M_0=0. Candidates need not satisfy the remaining global independence tests; requiring that already would make the proposed relaxation tautological.

Let q(P)=|H|, p_P(S)=α(H−N_H(S)), and d_P(a)=|N_H(a)|. The exact root budget is

    p_P(∅)≤K−1,
    p_P(S)≤K−|S| for nonempty S⊆A,
    d_P(a)≤K−1.

Let c_(K,d) be the maximum q among actual candidates satisfying this budget. The conjecture asserts that a convex mixture of actual members of F_(K,d), subject to these inequalities on their averages, has the same maximum order c_(K,d).

These are the exact candidate-domain predicates. Stronger domains, for example those additionally enforcing every vertex's predecessor degree floor before mixing, define different relaxations and must be stated separately.

## ROOT-MIX-02 — The conjecture holds for d≤2

For d=0 or 1, take a maximum predecessor core and add respectively an isolated root, or a separate root-arm edge. Its independence is at most K and its core order is M_(K−1). No candidate or mixture can exceed that predecessor order bound.

For d=2 and K≥2, apply LIFT-03 to a maximum predecessor graph of allowance K−1, and choose the new middle point x as the root. Its degree is two and its nonneighbor core is exactly the old predecessor graph. A maximum predecessor at positive allowance has an edge, as required by the lift. This also attains M_(K−1), proving equality for the mixture bound.

Thus the first possible failure is K=3,d=3. The following example proves that failure.

## ROOT-MIX-03 — Actual capacity at K=3,d=3 is four

The predecessor value M_2=5 follows from the five-cycle construction and the degree contradiction at order six: neighborhood independence gives maximum degree two, while a nonneighbor core of allowance one has at most M_1=2 vertices, forcing degree at least three.

If a triangle-free order-nine graph had independence at most three, every vertex would have degree at most three. Its nonneighbor core would have allowance two and at most five vertices, forcing degree at least 9−1−5=3. The graph would be three-regular on nine vertices, contradicting the even degree sum. Thus no such order-nine graph exists.

An attaining degree-three-root graph on eight vertices is supplied by CONSTR-BIP-01. Explicitly, use arms a,b,c and a four-point core with edges 12 and 34 and supports

    S_1={a}, S_2={b,c}, S_3={b}, S_4={a,c}.

It is triangle-free with independence three. Its root plus a core transversal attains three. Therefore c_(3,3)=4 over the entire unrestricted candidate family. The exclusion is not inferred from a selected catalogue or a restricted support class.

## ROOT-MIX-04 — Actual candidates give mixture order 13/3

Use the four-point candidate L just displayed. Its response has p(∅)=2, p(S)=2 for every singleton S, p(A)=0, and the three two-arm responses are 1,1,0. Every arm has two core contacts.

For a five-point candidate U, take the core cycle 1—2—3—4—5—1, with singleton supports

    S_1=S_3={a}, S_2=S_4={b}, S_5={c}.

This is an actual triangle-free rooted candidate with maximum degree three and a legal allowance-two predecessor core. It fails the target independence bound, which is precisely what the budget is intended to detect. Its response has p(∅)=2, p(S)=2 for every singleton S, p(A)=0, and two-arm responses 2,2,1. Its arm core-contact counts are 2,2,1.

Take the three cyclic relabelings of a,b,c of each candidate. Give each relabeled L weight 2/9 and each relabeled U weight 1/9. These are six actual named members of F_(3,3); no fictional local state or twin restriction is used.

For each named subset of the indicated size, the averages are:

| Quantity | Average over L relabelings | Average over U relabelings | Combined mixture | Required bound |
|---|---:|---:|---:|---:|
| Core order | 4 | 5 | 13/3 | To be maximized |
| p(∅) | 2 | 2 | 2 | 2 |
| p(singleton) | 2 | 2 | 2 | 2 |
| p(two arms) | 2/3 | 5/3 | 1 | 1 |
| p(all arms) | 0 | 0 | 0 | 0 |
| Core contacts at each arm | 2 | 5/3 | 17/9 | 2 |

All averaged budget constraints pass. Yet 13/3>4, disproving ROOT-MIX-01 for the canonical unrestricted root family.

## ROOT-MIX-05 — The mixture optimum is exactly 13/3

For any positive-weight candidate, all core supports are nonempty. Let T be the sum of its three two-arm response coordinates. Equivalently, T counts its singleton-supported core points: deleting the neighbors of two arms leaves exactly the points supported on the remaining arm, and those points are independent.

Every candidate has q≤5. If q=5, the allowance-two core must be a five-cycle: its degrees are at most two, and the predecessor M_1=2 forces degree at least two. The whole-candidate degree ceiling three then allows exactly one arm contact per core point. Thus T=5.

If q=4, the core has no isolated point: an isolated point and an independent pair among the other three would violate allowance two. Hence no support can have size three under the whole-candidate degree ceiling. Points with size-two supports form an independent group, since any two such supports on three arms intersect. There are at most two of them. Thus T≥2.

For q≤3, T≥0 suffices. In all cases,

    3q≤T+10.

The averaged two-arm budgets give average T≤3, so every feasible mixture has average q≤13/3. ROOT-MIX-04 attains equality. The exact result is therefore

    actual capacity = 4;    mixture capacity = 13/3.

The corresponding full orders are eight and 25/3. Rounding the mixture bound down still gives eight, so this example does not refute a rounded-value conjecture.

## ROOT-MIX-06 — A cross-root predecessor filter repairs this first case

The five-point candidates have one arm of total degree two. At candidate order nine, the universal predecessor degree floor would require every vertex to have degree at least three. Adding that floor as a POINTWISE predicate on each actual candidate removes every q=5 candidate: with a five-cycle core, supports must be singleton and have color-class sizes 2,2,1.

The strengthened domain consequently has actual and mixture capacity four at this case. This does not prove integrality for that strengthened domain at general K,d. It identifies the missing structure here: root-based averaging can conceal a failure at a different root, and relabeling distributes that failure among named arms.

Averaging the degree-floor inequalities is not the same repair. In the exhibited mixture they also pass: each arm's expected total degree is 26/9, while the expected floor q−2 is 7/3. The predicate must reject each offending candidate before mixing, or an equally strong integral constraint must be proved.

## ROOT-MIX-07 — Pointwise degree consistency suffices before averaging (OPEN)

Explanatory conjecture: the unrestricted mixture advantage is caused entirely by moving a predecessor ORDER obstruction between roots. Enforcing the predecessor degree floor separately on each actual candidate removes every such advantage; no additional compatibility constraint is needed to make the averaged capacity exact.

Precisely, for every K≥2 and d≤K, strengthen F_(K,d) by requiring, for every vertex z of each candidate of full order n,

    n−1−M_(K−1)≤deg(z)≤K.

Keep all the other ROOT-MIX-01 predicates and exactly the same averaged response budget. Do not require the full independence condition at every root; that would already enforce the target legality. The conjecture is that the strengthened mixture optimum equals the actual legal core capacity c_(K,d).

The K=d=3 repair is a positive control, not evidence of a general proof. Subsequent [pointwise consistency tests](ramsey_pointwise_root_consistency_tests.md) prove the conjecture for every d≤2 and all K≤4. They also give an actual q=12 candidate at K=d=5 that passes all pointwise degree conditions, but its proposed mixture fails the two-arm budget. The explanatory claim remains unproved in general.

A decisive falsifier consists of a finite mixture of actual candidates satisfying every pointwise predicate and every averaged budget, whose average core order exceeds a proved upper bound on actual legal core capacity for the same K,d. Every state and every coefficient must be supplied, and the upper bound must cover the complete legal family. Even a gap lost after rounding refutes this exact-equality conjecture.

If such a counterexample exists, cross-root degree consistency is insufficient: the remaining obstruction concerns independence structure or joint incidence beyond predecessor order. Adding another filter would create a new conjecture, not preserve this one. Conversely, failure to find a counterexample is not a proof. A proof of this conjecture would establish a principled convex-capacity reduction, but would not by itself supply an efficient way to evaluate the complete candidate family.

## Consequence for the original objective

The unrestricted conjecture is now disproved for an explicit, fully specified candidate domain at its first nontrivial root size. This is stronger than the earlier clone-boundary example. Actual predecessor cores and full named supports do not by themselves make averaged boundary constraints exact.

The example leaves two distinct questions open: whether rounding the unrestricted mixture optimum always gives the actual capacity, and whether a source-defined, stronger cross-root candidate domain has an integrality theorem. Neither is assumed. Enforcing the full independence requirement at every root would already impose the original legality condition, so such a purported repair would be circular as a simplification.
