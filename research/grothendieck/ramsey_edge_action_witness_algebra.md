# Edge-action witness algebra: commuting suppression and collective triangle activation

Parents: LEM-BLADE, CAT-CUT, LEM-COMP and the weighted-obligation results. Fixed full supports and named core points are assumed throughout. These are exact action identities and structural limitations, not an edge-selection algorithm. No checker, optimizer, or graph search was run.

## LEM-ACT-01 — The independence filter factors into local edge operators

Let W have named core basis f_x, with dual functionals f_x*. Define N_x(ω)=f_x∧ι_(f_x*)ω and N_xy=N_xN_y. On a coordinate blade f_Y, N_x is one exactly when x∈Y, and N_xy is one exactly when both endpoints lie in Y. These are commuting idempotents. No metric is required.

On grade r, the independent-set projector is exactly

    P_(H,r)=∏_{xy∈E(H)}(1−N_xy).

Every nonindependent coordinate blade contains an installed edge and is killed by its factor; independent blades survive every factor. Thus the projector used in LEM-BLADE-03 need not be supplied as an opaque independent-set list: it has an exact factorization from installed incidences. Expanding or evaluating it can still be expensive.

For a batch F of missing edges,

    P_(H+F,r)=∏_{e∈F}(1−N_e)P_(H,r).

The factors commute. Products N_eN_f retain precisely witnesses containing the union of the two edge endpoint sets, accounting for overlap when several actions kill the same witness. The corresponding matched-basis operator is (Λ^K L)P_(H+F,K), with the generic incidence map L unchanged because the full supports are fixed.

## LEM-ACT-02 — Triangle activation has exact one-, two-, and three-action terms

Let b_e∈{0,1} record installed edges and x_e∈{0,1} candidate additions; x_e=0 on already installed edges. Keep a separate coordinate f_T for each core triple T and define

    T(b)=Σ_{T={u,v,w}} b_uv b_vw b_wu f_T.

Expansion of T(b+x)−T(b) has three kinds of terms: one new edge with two installed edges; two new edges with one installed edge; and three new edges. For a single missing edge xy, the activated witnesses are exactly the common neighbors of x,y in H. A common-neighbor test applied separately to each action at the initial state misses the second and third kinds.

For example, in an empty three-point core each edge is individually triangle-safe, but adding all three edges creates a triangle. There is no order dependence in the final graph; there is a collective, nonadditive constraint on the chosen batch.

## LEM-ACT-03 — Fixed-support completion is hitting demands while avoiding forbidden action sets

Let E be the available missing core edges and let Y range over the current independent groups that violate the required independence conditions. This includes minimal support-deficient groups and independent K-core-sets; after proper-cut legality, only the top independent matched bases remain. Put D_Y={e∈E:e⊆Y}.

A batch F destroys every current obstruction iff F meets every D_Y. Installing edges cannot create a new independent set, so no new independence obstructions appear. If some D_Y is empty, the obstruction cannot be removed by the permitted additions.

Triangle-safe batches form a downward-closed family T_H: every subset of a safe batch is safe. Batches leaving at least one independence obstruction form another downward-closed family

    B_H=⋃_Y {F:F⊆E\D_Y}.

Legal completions are exactly T_H\B_H. Equivalently they are the faces of the relative simplicial pair (T_H,T_H∩B_H). This gives an exact incidence description, not a claim that homology detects every completion. Scalar Euler characteristics can cancel and must not be used as emptiness tests without a further theorem.

With triangle-free H, the minimal forbidden sets for triangle safety have size at most three: one candidate edge closing an installed wedge, two closing an installed edge, or three forming a new triangle. Degree caps may be added as further downward-closed constraints; their forbidden sets need not have size at most three.

Complementary edges are harmless for triangle safety and can be included without changing that status. They are cone directions in the triangle-safety complex, but not necessarily in a separately imposed degree-budget complex. Their fixed-support existence closure remains justified by LEM-COMP-02.

## LEM-ACT-04 — Order does not select legality for a fixed batch

At fixed supports and with additions only, the final carrier H+F is independent of the order of additions. If H+F is triangle-free, every intermediate prefix is triangle-free. Independence can only decrease. Intermediate partial fillings can still fail the target independence bound until enough edges have been installed; this is not a claim that every prefix is already a legal Ramsey graph.

Thus searching edge-addition histories duplicates work if only the final fixed-support completion matters. Genuine additional transition issues arise when supports or the root change, when vertices are added, or when edges are deleted. The annihilating projector is not invertible: an encoding retaining only its surviving blades cannot restore deleted witnesses without further source data.

## LEM-ACT-05 — Triangle-safe action sets are not generally a matroid

Four singleton-supported core points on four distinct arms have K₄ as their available-edge graph. In the action complex, triangles {12,13,23} and {12,14,24} are minimal forbidden sets. They share edge 12. Removing that shared edge from their union leaves {13,23,14,24}, a four-cycle and therefore a triangle-safe action set. It contains no forbidden circuit.

This violates matroid circuit elimination. Hence triangle-safe edge choices cannot generally be encoded exactly as the nonvanishing blades of one linear representation/outermorphism. The transversal matroid on point-to-arm support assignments is a different object; its matching property must not be transferred to the edge-action family.

## What this opens

The formerly opaque independent-set filter now has a product of local incidence operators. The addition problem is a static competition between an upward completion requirement (hit all witness demands) and downward safety constraints. The six-label equality constructor is a special case where those constraints reduce to a bipartite matching; the general action complex need not share its matroid structure.

Possible exclusion certificates can retain a small family of witness demands together with the action conflicts that prevent any transversal. Construction requires an actual conflict-free transversal, not a favorable scalar score. No bounded size of such a certificate, efficient universal solver, or new Ramsey threshold is asserted.
