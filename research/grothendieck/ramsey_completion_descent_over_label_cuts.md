# Completion descent over named label cuts

Parents: ROUTE-EXTREMAL, ROUTE-GROWTH, LEM-COMP, LEM-MASK. This instantiates a category of interfaces and its restriction maps. It does not assume that locally legal fillings glue legally, and does not claim a new Ramsey bound. All arguments are symbolic.

## Fixed carrier data

Fix K named arms A, a root v, and a finite roster X of named core points. Each x has a prescribed nonempty full support S_x⊆A. Root-arm and arm-core contacts are fixed; core edges are the variables. Each available edge joins disjoint supports. Use the global complement closure Z from LEM-COMP-02: all edges with S_x⊔S_y=A are installed. This preserves fixed-support existence. Do not quotient by isomorphism: overlap identities use the actual named points.

For J⊆A put X_J={x:S_x⊆J}. This retains points whose ENTIRE support lies inside J; it is not a truncation of every point's support. One has X_J∩X_L=X_(J∩L).

## CAT-CUT-01 — A genuine presheaf of local fillings (proved)

Objects are proper label subsets J⊊A; arrows are inclusions I⊆J. A section in L(J) is a total binary core-edge assignment on X_J satisfying:

1. every installed edge has disjoint endpoint supports;
2. the graph is triangle-free;
3. for every I⊆J, its induced graph on X_I has independence at most |I|.

Restriction along I⊆J is induced restriction to X_I. These maps compose and preserve all three conditions, so L is a contravariant set-valued functor on the interface poset.

The hereditary clause (3) is essential. Merely assuming α(H_J)≤|J| would not ensure that restriction satisfies the smaller allowance |I|. Declaring local feasibility to be a presheaf without this check would be incorrect.

The elementary cut counts and their polynomial are readouts of these sections. They are not the sections themselves.

## CAT-CUT-02 — Compatible proper-cut fillings have a unique raw glue after complement closure (proved)

Take one section per proper J, with exact agreement after restriction to every overlap. Every partial-union available edge xy has S_x∪S_y⊊A and is therefore visible in a proper cut. Agreement assigns it a unique global value. Overlapping-support edges are forbidden; complementary edges are fixed by Z. Thus the family determines one complete core graph H=Z∪R.

Conversely any complement-closed legal graph gives such a compatible family. The restriction map from legal complement-closed completions to the inverse limit of local fillings is injective.

It suffices to retain the K maximal proper cuts J_a=A\{a}, with their overlap conditions and hereditary subcut tests. Every partial-union edge appears in at least one of them. These are K charts, not K independent tests: their intersection constraints are essential.

## CAT-CUT-03 — Exactly two kinds of obstruction remain at the full boundary (proved)

The raw glue is a legal triangle-free graph with independence at most K iff both of the following are absent:

A. A core triangle xyz whose three nonempty supports partition all of A.
B. An independent K-set of core vertices whose support union is all of A.

Proof for triangles: any core triangle must have pairwise disjoint supports. If their union were proper, the triangle would appear in that proper cut, contradicting local legality. Complementary edges cannot belong to a triangle. Triangles involving arms or the root are already excluded by support-disjointness and the fixed root incidence. Thus only the full-boundary triangles in A can escape the proper charts.

Proof for independent sets: an independent core group with proper support union J lies in X_J and has size at most |J|. It can join at most K−|J| arms. A core independent K-set cannot have proper union, so it must be of type B. If B is absent, α(H)≤K−1, and sets containing the root also have size at most K. A core group with full union can join no arms. These facts establish sufficiency; necessity follows from global legality.

Therefore the image of the injective restriction map is exactly the compatible families whose raw glue has neither obstruction A nor B. This is a precise finite gluing criterion. It does not say that the inverse limit is easy to compute or that nonempty local section sets have a compatible family.

### Two small examples distinguish the obstructions

For K=3, take three core points supported respectively on {a},{b},{c}, and install their triangle. Every proper cut contains at most two points, satisfies its local independence allowance, and has no triangle. The local sections agree, but their raw glue has a spanning triangle. This rejects that family, not every completion of those supports.

For K=3, instead use the three pair supports {a,b},{a,c},{b,c}. All core edges are forbidden by overlap. Every proper cut contains at most one core point, so all local sections exist and agree. The full core is an independent three-set, spanning all arms; it joins the root to give four. Here the support assignment itself has no legal completion.

## CAT-CUT-04 — The spanning independent obstruction is a matched support basis (proved)

Let Y be an independent K-set in the raw glue from compatible proper cuts. For every U⊆Y:

- if its support union J is proper, the local cut gives |U|≤|J|;
- if its union is all A, then |U|≤K=|A|.

Hall's condition therefore holds on every subset. Y has a perfect matching to the K arms through its support incidences. It is a basis of the support transversal matroid, realized by mutually nonadjacent core points.

Consequently obstruction B is equivalently an independent matched basis. With independent formal coefficients in the incidence map, its top exterior image is nonzero. This is an exact witness interpretation, not a claim that ordinary numerical rank or a scalar trace decides existence.

## CAT-CUT-05 — Complement closure is not natural under changing the boundary (proved by counterexample)

Global complement closure adds no edges within X_J for proper J. Closing the local cut relative to J can add different edges, since two supports may cover J without covering A.

For an explicit legal example let A={a,b,c}, with core points x,y,z supported on {a},{b},{c}. Install core edges xz,yz and not xy. The core is a path and the full rooted graph is triangle-free with α=3: each independent core group has distinct singleton labels, and core independence is two. In the cut J={a,b}, x and y are locally complementary. Local complement closure adds xy, which is harmless inside that cut but creates the global triangle xyz.

Thus closing each chart separately cannot replace global closure. This is a failure of compatibility with restriction, not a failure of the global closure lemma.

## The order-40 boundary in this language

The recorded edge floor at order 40 forces a degree-nine root. Its core has 30 vertices and independence at most eight. After global complement closure, use nine maximal proper charts, one omitting each arm; their intersections have allowances 9−|D| when D is the set of omitted arms. Every unknown partial-union edge is visible in at least one chart.

A surviving full-boundary triangle has one of seven support-size partitions:

    1+1+7, 1+2+6, 1+3+5, 1+4+4,
    2+2+5, 2+3+4, 3+3+3.

The other remaining obstruction is an independent nine-point support basis. These are exact boundary obstruction types, not merely histogram tests: the actual supports and installed edges decide whether they occur.

A support equal to all nine arms would give an isolated core vertex, since every other support is nonempty. Removing it would leave 29 vertices with independence at most seven, contradicting the known M_7=27. Thus no such full-support vertex occurs in a legal order-40 candidate; in this boundary case the nine proper charts cover every core point as well as every unknown partial-union edge. This does not exclude other support assignments.

## Link to the six-label equality constructor

For the complete pair frame at K=6, equality in the quartet and degree bounds fixes the omission count in each quartet. The spanning triangles are the partitions of all six labels into three pairs. Choosing omissions to meet both families becomes the prior bipartite perfect-matching construction. The prior six-label independence argument then excludes independent core bases. This is a concrete case where the two boundary obstructions are resolved by a source-derived incidence construction. No corresponding resolution for nine arms is asserted.

## What is and is not obtained

We have defined actual objects, sections, restrictions, a unique raw gluing operation, and the exact image of globally legal completions. Fixed names prevent an unnoticed change of boundary identification; quotienting by isomorphism would require explicit transport data and coherent overlap isomorphisms. This is not a general sheaf theorem for legality under arbitrary covers, a cohomology computation, or a decision procedure smaller than the original incidence data.
