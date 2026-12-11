# EXTREMAL: a concrete base-defined capacity bound and its failures

Parent: ROUTE-EXTREMAL. This batch tests a specified upper-bound rule rather than continuing the balance branch. Let H be a bipartite matched base with K vertices on each shore, so α(H)=K, and assume every base degree is at most K.

## EXTREMAL-10 — Repair-pair capacity bounds every legal exterior over H (proved)

Put b_v=K−deg_H(v). Define a bipartite repair graph R_H on the same shores: uv is an edge of R_H iff u,v are nonadjacent in H and α(H−{u,v})≤K−1. Let B(H) be the maximum cardinality of an integer multiset of repair edges using each vertex v at most b_v times. Then every legal exterior Q at independence bound K satisfies |Q|≤B(H).

Proof: each exterior vertex x has an independent base support S_x. The group {x} requires α(H−S_x)≤K−1. THR-17's minimum-cover argument supplies a repair subset of size at most two. A singleton cannot suffice: the opposite base shore remains an independent K-set. A two-element repair must have one vertex on each shore and hence is an edge of R_H. Select one such pair per x. Since G is triangle-free with α(G)≤K, every degree of G is at most K. Thus x-to-base contacts at v number at most b_v, and the selected pairs obey these capacities.

By integral bipartite max flow/min cut,

    B(H)=min_{C a vertex cover of R_H} Σ_{v∈C} b_v.

This is a source-defined upper bound using only H and K; no exterior contacts are inputs. Consequently E_K≤max_H B(H), with H ranging over all eligible matched bases. This does not prove equality or an efficient global maximization over H. The subset proof uses bipartiteness essentially. Choosing witnesses does not license deleting the other actual contacts.

## EXTREMAL-11 — Every base attains its repair-pair capacity B(H) (refuted)

Take H=C₆, K=3. Each b_v=1. Its only independent repair pairs are the three opposite pairs D₀,D₁,D₂, so B(H)=3. Any exterior support must meet both shores and therefore is precisely one D_i (these mixed pairs are maximal independent sets). With three exterior vertices the capacities force one of each type. Any two distinct types leave the third opposite pair independent in the residual. If the corresponding exterior vertices were nonadjacent, they and that remaining pair would form an independent four-set. Hence all three exterior vertices must be pairwise adjacent, forming a triangle. Three are impossible. Two suffice: choose distinct D_i supports and join their exterior vertices. Thus the exact exterior maximum for this base is two, strictly below B(H)=3.

The upper bound forgets the compulsory contacts between exterior vertices. The counterexample is a fixed-base failure; it does not refute the upper inequality.

## EXTREMAL-12 — Saturating B(H) and passing every one- and two-exterior-group test ensures full legality (refuted)

Take K=4 and H the four-index crown (K₄,₄ minus its diagonal matching). Each base degree is three, so each capacity is one. Its repair graph consists of the four diagonal pairs and B(H)=4. Add four mutually independent exterior vertices x_i with support D_i. All capacities are saturated and the whole assignment is triangle-free.

A singleton group leaves a three-index crown, independent capacity three, so load is 1+3=4. A pair leaves a two-index crown (two disjoint edges), capacity two, so load is 2+2=4. But a triple leaves the remaining diagonal pair, two nonadjacent vertices, so its load is 3+2=5. The assignment is illegal despite full capacity use and all pair tests. Even the full four-vertex group passes (it leaves an empty base); inspecting only maximal exterior independent sets would miss the triple.

## Interpretation

EXTREMAL-10 is a genuine uniform capacity bound for a fixed base, and gives a bound across bases after taking their maximum. EXTREMAL-11 locates a missing exterior-triangle obstruction. EXTREMAL-12 shows that adding pair tests and exact saturation still misses higher independent-group constraints. These examples test the proposed capacity rule directly; no balanced weighting hypothesis or claimed classification of all extremal graphs is needed.
