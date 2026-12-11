# Disjoint-neighborhood extension lemma

A coloring is legal for [a,b] if it contains no first-class clique of size a and no second-class clique of size b. The closed first-class neighborhood of a vertex consists of the vertex and all its first-class neighbors.

**Lemma.** Let a,b ≥ 3. Let H be legal for [a,b−1]. Suppose t designated vertices of H have pairwise disjoint closed first-class neighborhoods, where 1 ≤ t ≤ a−1. Then H has an explicit legal extension for [a,b] by a−1+t vertices. All old links retain their classes.

**Construction.** Form a−1 groups of new vertices. For each designated vertex v, make one group consisting of a pair s,v′. Give s a first-class link to v only among the old vertices. Give v′ first-class links precisely to the old first-class neighbors of v (not to v itself). Each remaining group consists of one vertex with no first-class links to H. Give all links between distinct new groups the first class. Give all remaining new links the second class, including the link within each pair. The number of new vertices is 2t+(a−1−t)=a−1+t.

**Proof.** A first-class clique of newcomers takes at most one vertex per group, hence has size at most a−1. A first-class clique meeting H cannot meet two new groups: an old vertex in it would have to belong to both designated closed neighborhoods, and the singleton groups have no first-class contacts in H. If the clique uses s, its only possible old member is v. If it uses v′, replacing v′ by v yields an old first-class clique of the same size. Thus no first-class clique has size a.

A second-class clique uses newcomers from at most one group. With at most one newcomer its size is at most (b−2)+1. If it uses both s and v′, its old members lie outside the closed first-class neighborhood of v. Replace the two newcomers by v. The result is an old second-class clique with one fewer vertex, of size at most b−2. Thus the original clique has size at most b−1.

**Corollary (one designated vertex).** Every nonempty legal [a,b−1] coloring has a legal [a,b] extension by a vertices: choose any old vertex and apply the lemma with t=1.

**Anchor identity.** Carry the designated vertices with the core. In the one-anchor corollary, any anchor gives the stated gain. The corollary does not assert equal future capacity for different anchors. A constructor that selects an anchor must state its selection rule. Do not use the first displayed row as an implicit anchor.

**Scope.** This is a guaranteed gain, not a maximum or an endpoint proof. For t>1 the designated vertices are a premise; the lemma does not assert that such a family exists in every predecessor. More generally, if the newcomers contain neither a first-class a-clique nor a second-class (c+1)-clique, their induced coloring has at most R(a,c+1)−1 vertices, regardless of their links to H. Here the newcomers have second-class clique size at most two. With a=3 the general cap is therefore five (R(3,3)=6); this particular construction adds only three or four.
