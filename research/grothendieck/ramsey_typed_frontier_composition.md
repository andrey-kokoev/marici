# Typed frontier composition and bounded capacity evaluation

Parents: LEM-CAP-COMP, ROUTE-EXTREMAL and ROUTE-GROWTH. This packet applies standard ordered and max-plus composition to the sealed graph operation. These are symbolic identities, not a new Ramsey threshold, solver, or claim of small state size.

## The operation type comes first

Fix a named boundary B with a fixed induced graph H_B. A piece has this boundary and its own interior. Composition identifies B and adds no edges between interiors. Interior rosters must be disjoint, or explicitly constructed as fresh named copies when that construction is admitted. Each component slot has its own interior namespace; candidate replacements within that slot cannot use names belonging to a partner. This namespace restriction remains part of the operation type when dominance is used. Every realizing piece remains available as a source record.

An edge rewrite inside a piece, a change to H_B, a root change, or new contact with an interior is a different operation. The reduced profile is not claimed sufficient for those operations. In particular, adding a sealed piece increases conditional independent-set counts, whereas installing internal edges can decrease them. These two kinds of continuation must not be conflated.

For a triangle-free piece P record s(P)=(q,p,d), where q is interior order, p(S) is the maximum size of an independent interior group compatible with an independent boundary selection S, and d(b) is the interior contribution to the degree of b. The boundary graph is part of the type, not an omitted coordinate.

## LEM-FRONT-01 — Sealed composition has an additive response

For pieces with disjoint interiors and common boundary,

    s(P ⊗ Q)=(q_P+q_Q, p_P+p_Q, d_P+d_Q).

The profile equality follows by choosing interior independent groups separately at each fixed boundary selection. All triangles belong to one factor. Degrees add at the boundary. The unit is the piece consisting only of B, with zero interior response.

The response composition is associative and commutative. Actual carrier composition is so up to the specified identification of disjoint interior names; it does not identify different names or forget the realizing pieces. Capacities need not remain within K during unrestricted composition; admission at K is a separate test.

## LEM-FRONT-02 — Dominance is preserved by every continuation of this type

Say P dominates Q when they have the same boundary type and

    q_P≥q_Q, p_P(S)≤p_Q(S) for all S, d_P(b)≤d_Q(b) for all b.

If Q composes legally with a sealed partner R at allowance K, P does too, with at least as large an order. This is immediate from LEM-FRONT-01 and the compatibility inequalities. Moreover P⊗R dominates Q⊗R.

Thus dominance is a preorder compatible with composition. For a finite candidate family, removing dominated states preserves the best achievable order after every permitted sealed continuation. Equal response states may share a capacity record, but their internal names do not become equal; retain a realizing representative and its scope.

Write Fr for retaining undominated states. Then, at the level of undominated responses,

    Fr(Fr(A) ⊗ Fr(C)) = Fr(A ⊗ C).

Here family composition takes all admitted pairs with disjoint interiors. This law concerns optimization with the same external operation type. It does not license pruning before a future operation that can inspect or change the interiors.

## LEM-FRONT-03 — Capacity functions compose by budget convolution

Combine p and d into a nonnegative response vector r. For a supplied finite source family define

    c(b)=max {q(P): r(P)≤b},

with c(b)=−∞ when there is no realizing piece. Keep a realizing piece at every finite attained maximum.

For sealed assembly of two such families,

    (c_L ⋆ c_R)(b)=max_(b_L+b_R≤b)[c_L(b_L)+c_R(b_R)].

Budgets can be restricted to nonnegative integer vectors. One direction follows by gluing attaining pieces under their allocated budgets. Conversely, every assembly supplies the two actual response vectors as admissible allocations. This proves equality, not just an upper bound. Convolution is associative: either grouping maximizes the same sum over the same joint allocations.

At allowance K the full budget is

    b_K(S)=K−|S| for independent S⊆B,
    b_K(b)=K−deg_(H_B)(b) for boundary degree coordinates.

If some required budget is negative there is no legal assembly. Otherwise the maximum full order is |B|+(c_L ⋆ c_R)(b_K). Boundary degree coordinates are redundant once triangle-freeness and all independence bounds are proved, but may help derive upper estimates.

This is a max-plus capacity law over a typed composition operation. It is not ordinary addition of the two independently maximized scalar capacities.

## LEM-FRONT-04 — Exact local tables are unnecessary if certified bounds meet

Suppose l_i≤c_i≤u_i pointwise. Finite lower values must come with actual realizing pieces; upper values must be proved for every piece in the declared source family. Monotonicity gives

    l_L ⋆ l_R ≤ c_L ⋆ c_R ≤ u_L ⋆ u_R.

The same statement holds through any finite expression formed from sealed composition and choice among source families (pointwise maximum). Choice and composition preserve the inequalities. Finite lower results retain constructors by tracing the chosen alternatives and budget allocations.

If the evaluated lower and upper bounds agree at a requested budget, capacity there is determined and attained, even if most local values remain unknown. This softens the target: a complete classification of all realized response states is not required merely to settle one capacity evaluation.

An upper bound applies to all Ramsey graphs only after coverage by the declared source families and operations is proved. Agreement on a selected family does not exclude a different family.

## Categorical interpretation and the remaining coverage problem

For a fixed boundary type, realized responses form an ordered additive composition system; dominance is stable under composition. Candidate families admit choice, and capacity evaluation converts sealed composition into budget convolution. This is the useful content of an ordered monoidal presentation here, not a claim that ordinary graph homomorphisms express the construction moves.

The universal root decomposition supplies the connection to predecessors: B=N(v), the left interior is {v}, and the nonneighbor core has allowance K−1. It covers the shape of every rooted candidate. It does not determine which attachments of predecessor cores realize each boundary response.

The next proof obligations are therefore separate:

1. Soundness: constructors and response composition preserve the declared relations.
2. Coverage: the upper estimate covers every predecessor core and every admitted boundary attachment, not only chosen examples.
3. Attainment: a lower construction realizes the order allowed by that upper estimate.

One can work on certified lower and upper response bounds before solving full frontier generation. No bound on the size of the frontier, no efficient convolution procedure, and no automatic generation of all predecessor attachments is claimed.
