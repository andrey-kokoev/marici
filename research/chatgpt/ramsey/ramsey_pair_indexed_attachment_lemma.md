# Pair-indexed attachment for [3,k]

**Lemma.** Let k ≥ 3. In target [a,b], the first class forbids a clique of size a and the second class forbids a clique of size b. Let B be a legal [3,k−1] core. Let F have vertex set B and an edge for each second-class pair. Suppose F has exactly k−1 edges.

Keep all core links. Add one root and one vertex (an arm) for each edge of F. Join the root to the arms in the first class and to B in the second. Join distinct arms in the second class. Join each arm to the two endpoints of its edge in the first class, and to every other core vertex in the second class.

The result is legal for [3,k] **if and only if** F has no isolated vertex and no component consisting of a single edge.

**Proof.** There is no first-class triangle. The root's first-class neighbors are mutually second-class. An arm's two first-class neighbors in B form a second-class pair. The old core was legal.

A second-class clique containing the root contains no arms and at most k−2 core vertices. For a second-class clique without the root, let J be its set of core vertices. J is a clique in F. The arms it can use correspond exactly to edges not incident to J. Thus the largest such clique with core part J has size |J| + k−1 − i(J), where i(J) counts edges with at least one endpoint in J, once each. It suffices and is necessary that i(J) ≥ |J| for each clique J of F.

The empty set satisfies this inequality. A singleton satisfies it exactly when the vertex is not isolated. A two-vertex clique satisfies it exactly when its edge is not an isolated component. For |J| ≥ 3, the internal edges alone give i(J) ≥ |J|(|J|−1)/2 ≥ |J|. This proves both directions.

## Corollary: construction and endpoint for [3,4]

Take a five-cycle in the first class, with its complement in the second. Both classes form five-cycles, so this is legal for [3,3]. Delete one vertex. The second-class graph of the remaining core is a four-vertex path. Its three edges satisfy the lemma for k=4. The construction gives four core vertices, one root and three arms, hence a legal witness of order eight.

For the upper bound, a [3,3] state has order at most five: at a root each class has at most two neighbors, since three would form a forbidden triangle of one class or the other. At any root of a [3,4] state, the first-class neighbors are mutually second-class, so there are at most three. The second-class neighbors form a legal [3,3] state, so there are at most five. Order is therefore at most nine. At nine every first-class degree would equal three. Their sum would be odd, whereas each first-class pair contributes twice. Hence eight is the maximum.

**Seed-preserving implementation.** Mark a pentagon vertex v. Use the other four vertices as B. The two first-class neighbors of v form a second-class pair e of B. Use v itself as the arm for e. Add only the root and the arms for the other two pairs. This writes no old link and needs no cyclic coordinates.

**Labels.** Identify each arm by its pair of core vertices, not by the order in which the pairs are listed. In the corollary, deletion of any pentagon vertex gives the same type of path. If later writes use the surviving labels, carry their identities through the deletion.

**Scope.** The criterion is exact for the specified attachment, not for all extensions of B. It does not select a suitable core for every target. The endpoint proof in the corollary is separate from the legality criterion.
