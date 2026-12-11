# EXTREMAL: balance, base choice, and separating witnesses

Parent: EXTREMAL-01/02 under ROUTE-EXTREMAL. Tight groups and balance have the definitions in [the first batch](ramsey_extremal_route_first_conjectures.md). The four universal claims below remain open after the symbolic attacks described here; none is promoted from a weaker example.

## EXTREMAL-06 — One-vertex nonextendibility forces balance for every matched base (open)

For any triangle-free G with α(G)=K which admits no triangle-free one-vertex extension with independence number at most K, and any matched 2K-vertex base H⊆G, its tight exterior groups have a nonnegative exact vertex cover by weights. The base is arbitrary; the existence of one favorable base is a weaker claim. Nonextendibility is not maximum order.

## EXTREMAL-07 — Every base of every extremal graph is balanced (open)

For every K and every graph attaining M_K, each matched 2K-vertex base has a balanced tight-group system. EXTREMAL-06 would imply this, since every extremal graph is nonextendible.

## EXTREMAL-08 — Every extremal graph has at least one balanced matched base (open)

For every K and every graph attaining M_K, some matched base has balanced tight groups. EXTREMAL-07 implies this; it in turn implies EXTREMAL-02, which asks only for some extremal graph/base per K.

## EXTREMAL-09 — Unbalanced tight groups always have a bounded-support separating weight vector (open)

There exists an absolute b such that for every legal source and matched base whose tight groups are unbalanced, there is a vector a on exterior vertices with support size at most b, Σ_v a_v>0, and Σ_{v∈J}a_v≤0 for every tight J. Linear separation supplies a vector but no uniform support bound. This claim includes nonextremal sources. A family requiring increasing support would refute it.

## A legal, fully maximum-set-covered source that is not balanced

Let H consist of two disjoint six-cycles, on a₀,…,a₅ and b₀,…,b₅. Its two parity shores each have size six and there is a perfect matching. In each cycle put D₀={0,3}, D₁={2,5}, D₂={4,1}. Add exterior vertices u,v,w with base supports D₀ in both cycles, D₁ in both cycles, and D₂ in both cycles respectively. The only exterior edge is vw. Set K=6.

All exterior supports are independent and disjoint, so no triangle occurs. Removing one support leaves two disjoint edges in each cycle, with total independence four. A singleton exterior group has load five and is slack. Removing the supports of u,v leaves D₂ from each cycle, four independent vertices, so {u,v} is tight. Similarly {u,w} is tight. The exterior edge excludes {v,w} and the triple. The empty group is tight. Hence α(G)=6 and every vertex belongs to a maximum independent set: core vertices lie in parity choices and exterior vertices in the indicated tight pairs.

The only nonempty tight groups are {u,v} and {u,w}. Balancing v forces the first weight to one; balancing w forces the second to one; then u has weight two. No balance exists. A separator is a_u=−1, a_v=a_w=1: total one, zero on both tight pairs.

This source does NOT refute EXTREMAL-06. It is extendible: the independent base support {a₀,a₃,b₂,b₄} hits every maximum independent set. It hits every base-only maximum set through a₀,a₃, which meet both parity shores of the first cycle; it hits the {u,v} maximum set at b₄ and the {u,w} maximum set at b₂. Attaching one vertex on this support is triangle-free and creates no independent seven-set. It is also not maximum-order at K=6. Thus neither EXTREMAL-07 nor 08 is refuted. The example proves that the coverage conclusion of EXTREMAL-01 alone cannot establish balance; any proof must use more of extremality or nonextendibility.

## Two sufficient balancing conditions (proved)

1. If a graph has nonnegative weights on its maximum independent sets giving every graph vertex weight one, then every matched base has balanced tight exterior groups: project each weighted maximum set to its exterior part and combine equal projections. Each projection is tight because the full set has size K. In particular a vertex-transitive graph has this property by averaging the automorphism orbit of a maximum independent set and normalizing its constant positive vertex coverage.

2. More locally, if base-preserving automorphisms act transitively on the exterior and at least one nonempty tight group exists, average its orbit. Every exterior vertex has the same positive membership count; normalize to one. This proves balance for that base even without maximum-order assumptions.

These sufficient conditions do not hold by definition for all extremal graphs. They are controls, not universal proofs.

## Remaining attack boundary

To refute EXTREMAL-06, the unbalanced source must also have no independent support hitting all maximum sets. The explicit example fails this test. To refute EXTREMAL-08 requires an extremal graph and proof that all its base choices fail balance. To refute EXTREMAL-09 requires an unbounded witness-support family, not the three-coordinate separator above. No such arguments have yet been obtained here.
