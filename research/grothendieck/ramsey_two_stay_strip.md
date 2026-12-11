# The full two-stay strip: joint law and all-orders separation

For every n ≥ 4 at grade n−2, the reachable rank over Q is C(n−1,2)−1. Every possible pair of stay positions gives an independent population vector. The positions are 2 ≤ i < j ≤ n except (2,3): a triangle-free graph on three vertices cannot require a cover of size two. Here rank concerns the populations on final shapes, not a claim about their distinguishability by futures.

## Closed joint law

Write τ(B) for the minimum positive-edge cover size on an induced set B. Then τ is the number of stays. Let T1,T2 denote their positions in a uniform order. For 0 ≤ i ≤ j let Q(i,j) = Pr(T1 > i, T2 > j). Choose a uniform j-subset B. It contributes zero unless τ(B) ≤ 1. Otherwise its edges form a star (or it has no edges), say with t edges. The uniform i-subset of B is edgeless unless it includes the center and at least one of the t leaves. Thus average over B the factor

$$1-\frac{i}{j}\left(1-\frac{\binom{j-1-t}{i-1}}{\binom{j-1}{i-1}}\right)$$

for these eligible B (use 1 if i=0). Single edges have two possible centers, but choose either: the forbidden event is the same. Do not sum over the two centers. The joint mass p_ij is Q(i−1,j−1)−Q(i,j−1)−Q(i−1,j)+Q(i,j).

For a fixed minimum cover x,y, specify the sign of xy and the four outside neighbor-type counts c_m (m=0,1,2,3). For B choose inclusion bits for x,y and counts r_m from each type. Its multiplicity is the product of C(c_m,r_m). Compute its edge count t and largest degree from these counts: τ(B)≤1 exactly when its largest degree equals t (use 0 for the empty set). This is the full formula from one template, with no graph catalogue. For a specified shape G the labeled history population is p_ij n!/|Aut G|.

To sum over templates rather than shapes, use the weight C(n,2)(n−2)! / (q ∏c_m!), where q is the number of minimum covers of size two in that template. Order the two chosen labels by label value. Skip smaller-cover graphs and non-triangle-free templates. Each labeled graph has then been marked exactly q times. The same count-by-types rule gives q by deleting two vertices and testing that no edge survives.

## Rank proof

Use formal variables 0 < x < y < 1. Place each vertex independently in an early, middle or outside set with weights x, y−x and 1−y. Let F_G(x,y) be the probability that the early set is edgeless and the early-plus-middle set B has cover size at most one. Conditional on both set sizes the two sets are uniform nested prefixes. Thus F_G is a fixed linear combination of the joint position probabilities for G, with polynomial coefficients independent of G. Adding isolated vertices leaves F_G unchanged.

Conditional on B, each vertex of B is early with probability z=x/y. If B has t edges and τ(B)≤1, the conditional edgeless probability is 1−z+z(1−z)^t, also valid at t=0. For a graph on m vertices the degree-m homogeneous part of F_G is therefore

$$y^m\sum_{t\ge0}c_t(G)[1-z+z(1-z)^t],\quad c_t=\sum_{B:\,\tau(B)\le1,\,|E(B)|=t}(-1)^{m-|B|}.$$

**Witness templates.** For m=d+2, d≥2, take two nonadjacent centers. Attach l leaves to the first center only and d−l leaves to both, for l=0,…,d−1. Each graph has a matching of size two and hence minimum cover two. For 1≤t≤d,

$$(-1)^{m-1-t}c_t=(1+[l=0])\binom dt-\binom lt+(d-l)[t=2].$$

To count, split B by its centers. With only the first center present, choose t leaves from d. With only the second, unused exclusive leaves cancel in the alternating sum unless l=0. With both centers present, either choose only exclusive leaves, or choose exactly one shared leaf and no others. The latter contributes the t=2 correction. With neither center present there are no edges.

**Independence at each degree.** The displayed d-by-d matrix is nonsingular. If a column combination with coefficients a_t vanishes, put P(k)=Σ a_t C(k,t), so P(0)=0. For l=1,…,d−1 the equations give P(l)=C−l a_2, where C=P(d)+d a_2; this holds at l=d by definition. The l=0 equation gives C=d a_2/2. But a_2=P(2)−2P(1)+P(0)=−C. Hence a_2=C=0, and P vanishes on 0,…,d, so all a_t vanish. Column signs do not affect rank. In the homogeneous polynomial, the t≥1 factors have distinct highest z-powers 2,…,d+1; discarding the constant term therefore preserves this rank. The degree-m components of the d witnesses are independent.

**Assemble orders.** At final order n, use those d templates padded with isolates for each d=2,…,n−2. Their polynomials are independent: read the highest total degree first and descend. Thus the rank of the joint position matrix is at least Σd=C(n−1,2)−1. The count of possible position pairs gives the reverse inequality. Multiplying each shape column by n!/|Aut G| does not affect rank. This proves the claimed reachable rank and the independence of all nonzero histories. No finite rank table is used in the proof.

## Incoming arrows

At n≥4 the second-stay-at-n histories give n−2 independent stay directions. The remaining histories give C(n−2,2)−1 increase directions (zero at n=4). The images intersect trivially. In the history basis, append S to a one-stay history or append I to a two-stay history; no reduction against a final-layer Gram matrix is needed.

[Calculator and checks](ramsey_two_stay_strip.py): checks 104 small cover templates against deletion-order counts, checks the full labeled joint populations at n=4,5,6, and verifies the witness ranks through n=11.
