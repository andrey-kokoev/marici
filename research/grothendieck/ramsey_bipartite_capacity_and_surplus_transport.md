# A sharp bipartite-core capacity and a predecessor lift that preserves surplus

Parents: LEM-FRONT, CAT-GATE, ROUTE-GROWTH and ROUTE-EXTREMAL. These are symbolic constructions and bounds. The value 3K−1 was already attained in the path-core packet; it is not a new unrestricted threshold. No priority claim is made for the elementary separator bound or the three-vertex lower-bound construction. No checker, optimizer, or graph-generation search was run.

## CAP-BIP-01 — Exact capacity for every bipartite nonneighbor core

Fix allowance K≥1 and root degree 0≤d≤K. Among triangle-free rooted graphs with α≤K whose nonneighbor core is bipartite, the largest order is exactly

    2K+d−1.

For the upper bound, the core H has α(H)≤K−1 because the root is independent from it. A bipartite graph on h vertices has α(H)≥ceil(h/2). Hence h≤2(K−1), and n=1+d+h≤2K+d−1.

The bound covers every bipartite core, not only paths, matchings, square-free cores, or selected attachment patterns. The construction below attains it for each d. In particular, maximizing over d gives the sharp family boundary 3K−1.

## CONSTR-BIP-01 — Tree cuts provide compatible attaining supports

For K≥2, choose any tree T on K named arms A. Introduce a root adjacent to every arm. For each tree edge e, deleting e partitions A into two nonempty shores L_e,R_e. Introduce two core points x_e,y_e, install their edge, and give them full supports L_e and R_e respectively. Install no other core edges.

The core consists of K−1 independent edge components. Every core edge has disjoint complementary supports, so the graph is triangle-free. Each arm meets exactly one endpoint of each component and has degree K including the root. Core endpoint degrees are at most K.

To prove independence, select a nonempty arm set S. A core component contributes zero to a compatible independent group exactly when S meets both shores of its tree cut; otherwise it contributes one. Let c_T(S) be the number of tree edges whose removal separates points of S. These are exactly the edges in the minimal subtree spanning S. Thus c_T(S)≥|S|−1, and

    |S|+α(core avoiding the neighbors of S)
      = |S|+(K−1)−c_T(S) ≤ K.

With no selected arm, the root plus one endpoint from each core edge is an independent K-set. Thus α=K and the order is 3K−1.

Delete any K−d arms, keeping the root and all core points. Heredity gives α≤K and triangle-freeness; the root plus a core transversal still attains K. The core is unchanged and the root degree is d. This gives order 2K+d−1. For K=1 use the two-point edge and delete its arm when d=0.

The tree is a source of full support assignments, not a claimed classification of all attaining assignments. The same named tree-cut certificate proves all the arm-set conditions simultaneously. It does not select different contacts for different tests.

## LIFT-03 — Any source edge gives an induced three-vertex lift

Let G be triangle-free with an edge va. Add three fresh named vertices u,x,y. Keep every old incidence and install exactly these new edges:

    u is joined to every old neighbor of a;
    y is joined to every old neighbor of v;
    u—x and x—y are installed;
    no other new edges are installed.

Thus u is a false twin of a on the old carrier, and the new vertices induce the path u—x—y. The neighborhoods N_G(a) and N_G(v) are independent. The new vertex x has no old neighbors, and u,y are not adjacent. Therefore the enlarged graph is triangle-free.

An independent set uses at most two new vertices. If it uses at most one, its size is at most α(G)+1. If it uses two, those vertices are u,y. Its old part I avoids N_G(a), and it excludes a because a∈N_G(v). Hence I∪{a} is independent in G, and |I|+2≤α(G)+1. Conversely a maximum old independent set together with x has size α(G)+1. Therefore

    |G'|=|G|+3,    α(G')=α(G)+1.

This is an explicit induced extension, not just an existence count. It gives the standard-type lower recurrence M_(K+1)≥M_K+3. A maximum-order graph at positive K has an edge, since the edgeless order K is beaten by K disjoint edges.

At the retained root v, the arms become N_G(v)∪{u}. Its new nonneighbor core is exactly the disjoint union of the old nonneighbor core and the edge xy. This identifies what the operation does to the predecessor decomposition.

## CAP-ODD-01 — Surplus requires a nonbipartite core, quantitatively

Define the global surplus over the bipartite-core family boundary by

    δ(G,K)=|G|−(3K−1).

If δ>0, the nonneighbor core at every root must be nonbipartite, by CAP-BIP-01. Since the graph is triangle-free, such a core contains an odd cycle of length at least five.

More precisely, let τ_odd(H) be the minimum number of core vertices whose deletion makes H bipartite. For a root of degree d and a legal graph of order n,

    τ_odd(H) ≥ max(0, n−2K−d+1).

Indeed, deleting t such vertices leaves a bipartite graph on h−t vertices whose independence is still at most K−1. Hence h−t≤2(K−1), which gives the inequality. Since d≤K, positive global surplus gives τ_odd(H)≥δ at every root.

This is a bound on a minimum deletion set, not a count of disjoint odd cycles and not an attaining law for arbitrary nonbipartite cores.

## LIFT-04 — The three-vertex lift transports surplus but cannot increase it

Since both n and K increase by three and one respectively,

    δ(G',K+1)=δ(G,K).

At the retained root, adding the disjoint core edge also leaves τ_odd(H) unchanged. The lift therefore transports an existing nonbipartite advantage and its boundary contacts, but cannot create a larger surplus. Iterating it from seeds with surplus at most D never exceeds 3K−1+D.

This is a decisive scope limit of the constructor, not a failure of induced predecessor growth in general. Root changes between applications do not change the numerical surplus identity.

## What the capacity question now requires

We have an attained capacity and a next-order exclusion for the whole bipartite-core family. We also have a universal induced lift from any source edge. Neither requires a fitted order sequence or an unattained numerical state.

To exceed that family capacity, a constructor must create additional nonbipartite core efficiency while preserving the full boundary constraints. A concrete next local test is a boundary-compatible replacement of two independent edge components by a five-cycle: both interiors have independence two, but their orders are four and five. With no boundary, this improves order by one. With a boundary, their response profiles and degree use can differ, and the replacement is not automatically admissible. The test must retain the actual supports and either prove response dominance or identify the exact remaining budget needed for the change.

No universal sharp Ramsey recurrence is asserted. These results identify both a proved construction regime and the structural feature needed to leave it.
