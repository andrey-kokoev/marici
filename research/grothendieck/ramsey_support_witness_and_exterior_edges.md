# EXTREMAL: split repair witnesses, full supports, and exterior edges

Parent: EXTREMAL-10–12 under ROUTE-EXTREMAL. The central distinction is between a two-contact witness contained in a support, the full installed support, and the graph on exterior vertices.

## EXTREMAL-13 — Every legal exterior can be reduced to repair-pair supports without losing legality (refuted)

Claim: for each exterior vertex, choose one two-contact repair witness within its full support. The resulting reduced supports can still realize a legal graph at the same order and K, even if exterior edges may be redesigned.

Counterexample: the circulant G on Z/13 with edge differences ±1,±5, at K=4. It is triangle-free since no sum of two permitted steps is a permitted step. It has independence four: {0,2,4,6} is independent. An independent five-set would have cyclic gaps at least two summing to 13. The possible gap multisets are (5,2,2,2,2), (4,3,2,2,2), or (3,3,3,2,2). The first has a forbidden distance-five pair. In either of the other two there are consecutive gaps three and two, again giving distance five. Thus no independent five-set exists.

Take base vertices 0,…,7, with shores {0,2,4,6} and {1,3,5,7}. Its edges are the seven consecutive path edges and chords 0–5,1–6,2–7: ten edges, with a perfect matching along the path. The five exterior vertices have base supports:

    8: {0,3,7}; 9: {1,4}; 10: {2,5}; 11: {3,6}; 12: {0,4,7}.

The exterior edges form the path 8–9–10–11–12. The base uses 20 degree units; the exterior supplies 12 more at base vertices, giving degree four throughout the base.

Every triangle-free 13-vertex graph with α≤4 is 4-regular. Neighborhood independence gives degree at most four; a vertex of degree at most three has at least nine nonneighbors, whose induced graph would have α≤3, contrary to R(3,4)=9. Replacing all five supports by pairs leaves only ten base–exterior edges, hence total base degree 20+10=30<32. Some base vertex has degree below four. Changing edges among exterior vertices cannot fix that. Thus no choice of pair witnesses can preserve legality, even with a new exterior graph. This uses the known smaller threshold R(3,4)=9 and a fully explicit order-13 construction, not a computational scan.

## EXTREMAL-14 — Full supports determine exact forced, forbidden, and optional exterior edges (proved)

Fix independent base supports S_x. The edge xy is forbidden by triangle avoidance iff S_x∩S_y is nonempty. It is required by the independence bound iff α(H−(S_x∪S_y))>K−2. Both conditions together exclude the support assignment. Neither condition leaves the edge optional at the pair level, not globally free. A triangle among required edges also excludes the assignment. Proof: inspect the triangle x,y,h and independent sets using both exterior vertices. Singletons must separately pass α(H−S_x)≤K−1.

## EXTREMAL-15 — Installing every allowed exterior edge preserves legality whenever some legal exterior graph exists (refuted)

Take K=4 and the four-index crown base, with four full supports D_i={l_i,r_i}. All supports are disjoint, so every exterior edge is individually allowed. Installing all gives K₄ and therefore triangles. But a four-cycle exterior works: every independent exterior group has size at most two, and its residual crown has independence 4−|J|. Thus a legal graph exists although adding all allowed edges is illegal. An individually permitted edge is not permission for simultaneous installation of all such edges.

## EXTREMAL-16 — A fixed full-support assignment is completable exactly by satisfying its joint edge clauses (proved)

Use Boolean variables e_xy for exterior edges. Assume H is triangle-free and each S_x is independent. Require:

1. e_xy=0 whenever S_x∩S_y≠∅.
2. For every exterior triple x,y,z: not(e_xy and e_yz and e_zx).
3. For every nonempty exterior subset J with |J|+α(H−⋃_{x∈J}S_x)>K, require at least one edge within J.

An empty disjunction for a bad singleton is false and rejects the support. Also require α(H)≤K. These conditions are necessary and sufficient: (1) and (2) exclude all triangles involving exterior vertices; (3) prevents each overloaded group from being independent. Conversely any independent set splits into an exterior independent J and an independent subset of its residual base, so it has size at most K. This is an exact finite clause formulation, not a claim of compactness, bounded clause size, or a new threshold.

Pair constraints from EXTREMAL-14 are precisely the size-two portion of (3). EXTREMAL-12 already shows that this portion is insufficient even at saturated pair capacity. Full supports, rather than chosen repair witnesses, must define the residuals.
