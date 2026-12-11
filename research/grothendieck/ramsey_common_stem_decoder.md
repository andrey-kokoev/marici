# Common-stem reconstruction lemma

Let G be a finite simple graph with no clique of size ℓ and no independent set of size k (ℓ,k ≥ 2). Give the labels an ordered orthonormal basis and let A be the sum of the basis blades of all independent sets of size k−1. For each label set T of size k−2, put L_T = I_T(A), using contraction by its basis blade; for the empty stem use the identity. Its coordinate support is precisely the set of labels u outside T for which T ∪ {u} is independent. Orientation signs do not affect this support.

**Lemma.** For distinct labels u,v, some L_T contains both in its coordinate support if and only if uv is an edge whose deletion creates an independent k-set.

**Proof.** If both complete T, every pair in T ∪ {u,v} other than uv is a nonedge. Since an independent k-set is forbidden, uv must be present. Deleting it makes this set independent. Conversely any independent k-set newly created by deleting uv must contain both endpoints. Removing them leaves a common stem T, as required.

**Corollary.** If G is edge-minimal under the two avoidance conditions, the union of the cliques on the supports of the L_T is exactly its edge set. Every admissible order has such a representative: delete edges while avoidance is preserved. Edge deletion cannot create a clique. The dual result for nonedges of an edge-maximal witness follows by complementation. Minimality means inclusion-minimal, not minimum edge count or unique representative. On a general witness the rule detects exactly the individually deletion-critical edges; it does not justify deleting all other edges at once.

## Reversible form on named carriers

Fix the label set V, including unused labels. Normalize blades in a fixed label order, with unit coefficient for each member. Write F(G) for the family of independent (k−1)-sets (equivalently its blade sum). For any such uniform blade family A, let D(A) be the relation whose pairs are jointly present in the coordinate support of a common stem contraction. Write G_A=(V,D(A)).

* **Local bijection.** For any edge uv of an admissible G, the stems common to u and v in F(G) correspond bijectively to independent k-sets created by deleting uv. The maps are T ↦ T ∪ {u,v} and X ↦ X minus {u,v}.
* **Contact round trip.** For any admissible G, G_(F(G))=G if and only if G is inclusion-minimal under contact deletion. This follows because D(F(G)) consists exactly of individually deletion-critical edges.
* **Blade round trip.** Call a family A consistent if a (k−1)-set belongs to A exactly when it contains no pair of D(A). This is precisely F(G_A)=A. Such A is the encoding of an inclusion-minimal admissible relation if and only if D(A) also contains no clique of size ℓ. Indeed, a putative independent k-set in G_A would have all its (k−1)-faces in A. Omitting either of two labels then exhibits their common stem, forcing a pair in the putative independent set. Thus no extra independent-k exclusion is required. With F(G_A)=A, the contact round trip gives minimality. Necessity follows from the definitions and the contact round trip.

Consequently F and A ↦ G_A are inverse bijections between the stated classes, not between arbitrary graphs and arbitrary blade sums. Complementation exchanges edge-minimal and edge-maximal relations with swapped parameters; the dual encoder uses limiting clique blades. No bijection between all witnesses and their choices of minimal reduction is claimed.
