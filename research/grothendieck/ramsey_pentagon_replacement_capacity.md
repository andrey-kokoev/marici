# Pentagon replacement: contextual gain without response dominance

Parents: CAP-BIP, CONSTR-BIP, LIFT-03/04, LEM-FRONT and CAT-GATE. Symbolic proofs and named constructions only. No checker, optimizer, or graph-generation search was run. The orders in the calibration are not new Ramsey thresholds. No historical priority is claimed for these small graph constructions.

## Setting

Use a root v, independent named arms A, allowance K, and a nonneighbor core that is the disjoint union of a five-cycle C and a remaining graph R. There are no edges between C and R. Full arm contacts are retained. For arm set S let p_R(S)=α(R−N_R(S)). The remaining independence budget for C is

    b(∅)=K−1−α(R),
    b(S)=K−|S|−p_R(S) for nonempty S⊆A.

The empty-set coordinate uses the stronger root-containing condition. The remaining degree capacity at arm a is K−1−d_R(a).

## LEM-PENT-01 — Five contact types suffice for existence in this sealed family

An arm's neighbors on C must be an independent set, hence have size at most two. Every such set extends to an independent pair on C. Adding the missing contacts to such a pair creates no triangle: the pair is independent, arms are independent, and C has no edges to R or to the root. Adding contacts cannot increase independence.

Therefore every legal assembly in this family can be transformed into one where each arm contacts a maximum independent pair on C. This is an explicit contact-addition closure for existence, not preservation of prescribed full supports or arbitrary later moves.

A legal assembly necessarily leaves room for those two contacts at each arm. The set {v}∪N_R(a) is independent, has size 1+d_R(a), and has no edge to C. Together with an independent pair in C it gives 3+d_R(a)≤K. Thus K−1−d_R(a)≥2.

Label the cycle 0,1,2,3,4 cyclically. Its five maximum independent pairs are P_i={i,i+2} modulo five. The graph whose vertices are these five pairs, with an edge for disjointness, is itself a five-cycle.

## LEM-PENT-02 — Exact residual-budget tests for the five types

Assign one type P_(t(a)) to every arm. For S⊆A set U(S)=union_(a∈S)P_(t(a)). Then

    p_C(S)=α(C−U(S)).

The response is exactly:

- p_C(S)=0 iff U(S) is all five cycle vertices;
- p_C(S)≤1 iff the selected types include two disjoint pairs;
- otherwise p_C(S)=2.

For the middle statement, two disjoint pairs cover four vertices, leaving at most one. Conversely, a family of maximum independent pairs with no disjoint pair has at most two distinct types, since the disjointness graph is a five-cycle. If the types are distinct they intersect in one vertex, and the two vertices outside their union are nonadjacent. The residual independence is therefore two.

Hence b(S)=0 demands full cycle coverage, b(S)=1 demands two disjoint selected contact pairs, and b(S)≥2 imposes no additional condition at that coordinate. Negative budget is impossible. In particular b(∅)≥2 is necessary. Together with the actual R, its triangle-free incidences, and the arm degree capacities, these tests are an exact admission test for the completed-contact form. Core degree caps follow from full triangle-freeness and the independence cap; the early filter |{a:j∈P_(t(a))}|≤K−2 can also be retained at each cycle vertex j.

The criterion has five local contact types, but still includes all arm-set obligations. No small or efficient general decision procedure is asserted.

## LEM-PENT-03 — A five-cycle cannot dominate two fully supported core edges

Suppose the old module consists of two separate core edges. Each edge has nonempty complementary endpoint supports covering A. Thus each arm has a two-bit signature specifying its contacted endpoint in each component, and each coordinate varies among the arms.

Some two arms must differ in both coordinates. Otherwise all signatures have pairwise Hamming distance at most one, which forces one of the two coordinates to be constant. Selecting these two arms removes every endpoint of the old module, so its residual independence is zero.

In any triangle-free five-cycle replacement, each arm contacts at most two cycle vertices. Two arms can therefore cover at most four vertices, leaving residual independence at least one.

Consequently no such pentagon replacement has pointwise independence response no larger than the old module. A universally dominating replacement is impossible. The extra vertex must use slack in its actual partner's boundary budget; equal unconditioned independence is insufficient.

## CONSTR-PENT-01 — An explicit replacement gains one vertex at allowance four

Use four arms a,b,c,d and retain a core edge xy. Its full supports are {a,b} at x and {c,d} at y. All arms contact the root. The new core module is the cycle 0—1—2—3—4—0, with no edges to x,y. Install these complete cycle contact sets:

    a: {0,2}
    b: {1,3}
    c: {0,2}
    d: {1,4}.

Each arm has two cycle contacts and one contact to xy. The graph has 12 vertices. Every arm's core neighbors are independent, and the core components are triangle-free, so the whole graph is triangle-free.

The exact residual budgets are:

| Selected arms S | Response from xy | Budget for the cycle |
|---|---:|---:|
| Empty | 1 | 2, using the root bound |
| One arm | 1 | 2 |
| Pair inside {a,b} or {c,d} | 1 | 1 |
| Pair crossing these groups | 0 | 2 |
| Three arms | 0 | 1 |
| All four arms | 0 | 0 |

The contact pairs for a,b are disjoint, as are those for c,d. Every triple contains one of these pairs of arms. All four arms together cover the cycle. LEM-PENT-02 therefore verifies every row. The root together with an independent pair in the cycle and one endpoint of xy is an independent four-set, so α=4 exactly.

This is an actual replacement of a legal 11-point predecessor frame at the same allowance. Use the tree path a—b—c—d from CONSTR-BIP-01. Keep its middle-edge core component xy. Replace its two leaf-edge components, whose support cuts are {a}|{b,c,d} and {d}|{a,b,c}, by the stated cycle. Boundary names and the xy incidences are preserved; the four removed core points are replaced by five fresh named points. This is a declared replacement, not an induced extension or a modification licensed by equality of profiles.

The profiles are incomparable. On S={a,c}, the old two-edge response is one and the cycle response is two. On S={b,c}, the old response is two and the cycle response is one. Both sets cross the xy support groups, where the remaining budget is two. Thus the partner admits the worsening coordinate as well as the improving one. Boundary degree use stays two contacts per arm.

## CAP-PENT-01 — Sharp capacity with one pentagon component and bipartite remainder

At allowance K≥4 and root degree 0≤d≤K, among graphs whose nonneighbor core is exactly one C_5 component plus a bipartite remainder R, the maximum order is

    2K+d.

The core bound gives 2+α(R)≤K−1, hence α(R)≤K−3. Bipartiteness gives |R|≤2(K−3), so n≤1+d+5+2(K−3)=2K+d.

For attainment, start from CONSTR-PENT-01 at K=4,d=4. Apply LIFT-03 at the retained root. Each application adds one arm and one disjoint core edge, so after reaching allowance K the core is C_5 plus K−3 edge components and the order is 3K. Independence is exactly K. Delete K−d arms to attain 2K+d; the root plus a maximum core independent set still attains K. Thus both the construction and next-order exclusion hold for every member of this declared family.

At K=3 the bipartite remainder must be empty. Root degree three is impossible: after the existence closure each arm has two cycle contacts, requiring six incidences, while each cycle vertex has degree two internally and permits at most one arm contact, allowing only five. For degrees d=0,1,2 the order 6+d is attained: with two arms choose disjoint cycle contact pairs, and delete arms for the other cases. Allowance K<3 is impossible for a core containing C_5.

## What changes in the target

The previous attained bipartite-core capacity was 2K+d−1. One isolated pentagon component permits exactly one extra vertex for K≥4. This is a proved gain with a matching family upper bound, not just surplus transport.

The gain cannot be represented by universal pointwise improvement of the old boundary profile. It comes from an incomparable response that fits a particular residual budget. Hence retaining only universally dominating upgrades would discard a valid constructor.

The next unresolved scope is interaction among several nonbipartite components, or a connected nonbipartite predecessor core. One must not extrapolate one independently attainable gain per odd component without proving compatibility of their arm-set responses. No unrestricted Ramsey threshold is changed.
