# Holonomy of named construction choices

Parents: CAT-GATE, LEM-FRONT, LEM-ACT, HOM-ACT and CONSTR-MIX-01. This is a finite transport criterion and its limits, not a geometric connection imposed on the graph. No checker, optimizer, or graph search was run.

## HOL-ACT-01 — Global sections are common fixed states when transport is bijective

Let a connected constraint graph have a finite set F_i of complete named choices at each node i. Assume every constraint is represented, and each edge ij requires exactly s_j=T_ij(s_i), where T_ij:F_i→F_j is a bijection and T_ji=T_ij^(-1). This is an additional source property, not a consequence of pairwise compatibility alone.

Choose a base node o and a spanning tree. Tree paths give bijections P_i:F_o→F_i. Each non-tree edge yields the loop permutation

    h_ij=P_j^(-1) T_ij P_i

of F_o. A global compatible assignment exists exactly when one state s∈F_o is fixed by every h_ij. Its states are then s_i=P_i(s). The construction and its converse prove the criterion. Changing the spanning tree or base changes the presentation, not the existence of sections.

This is holonomy in a finite choice groupoid. A nonidentity loop need not exclude a section: it may have fixed states. Separate nonempty fixed-state sets are insufficient unless they have a common member. The same named choice must return around every loop.

The theorem requires complete local states and coverage of all constraints. Higher-arity obligations cannot be discarded merely to obtain a pairwise diagram. One may encode them in larger states, but bijectivity must then be checked again.

## HOL-ACT-02 — Holonomy can force a capacity loss

Suppose state s_i has an attained weight w_i(s_i), counting only vertices owned by that component. Shared vertices are accounted for once in a constant boundary contribution c. Put u_i=max w_i and U=c+Σ_i u_i.

Under HOL-ACT-01 the exact assembly capacity, when sections exist, is

    c+max_(s fixed by all h_ij) Σ_i w_i(P_i(s)).

Its deficit from U is

    min_(s fixed by all h_ij) Σ_i [u_i−w_i(P_i(s))].

Thus failure of every common fixed state to attain all local maxima proves a positive integral capacity loss. An attaining fixed state supplies the actual assembly. This is the compatibility-loss formula with a specific transport structure, not a claim that every Ramsey interface has such a structure.

A constructor or exclusion for this diagram has universal Ramsey scope only after the source coverage gate is proved. In particular, failure of the maximizing-state transport does not alone exclude lower-weight states or other attachment families.

## HOL-ACT-03 — Alternating matching is an exact holonomy control

For a cycle of candidate edges e_0,…,e_(m−1), require exactly one selected edge at each cycle vertex. With selection bits b_i, the local constraint is

    b_i=1−b_(i−1).

Each step is an invertible flip of {0,1}. Around the full cycle the transport is flip^m. An even cycle has identity holonomy and exactly two sections, the alternating matchings. An odd cycle has flip holonomy and no section.

The residual eight-cycle in CONSTR-MIX-01 is the even control: the transport returns the initial choice and yields the two named four-edge matching bundles. This explains the source-derived construction. The odd-cycle control proves an exclusion for that matching task, not an unrestricted Ramsey order.

## HOL-ACT-04 — Linear invariant vectors are not fixed named choices

Linearizing the binary flip gives X=[[0,1],[1,0]]. It always has the nonzero invariant vector (1,1), although the flip fixes neither discrete state. Hence a nonzero kernel of I−X is not a constructor. It can represent a mixture of incompatible choices.

For an actual permutation matrix P on a complete named-state basis, trace(P) counts its fixed basis states. For several loop permutations, one can instead form the diagonal projectors D_h whose s entry is one exactly when h(s)=s. The product of these projectors retains precisely the common fixed named states. This exact labelled construction is different from looking for arbitrary invariant vectors, an averaged invariant subspace, or an unspecified scalar trace.

The exterior algebra does not alter this distinction. A fixed linear combination of action blades need not be a fixed coordinate blade. Recovering an actual construction requires the latter, with its recorded state realization.

## HOL-ACT-05 — General relations do not inherit the bijective theorem

An implication g⇒f permits (g,f)=(0,0),(0,1),(1,1), so it is not invertible transport. More generally, relational return along every loop can fail to establish global consistency.

As an abstract control, put three possible colors at each node of K_4 and require different colors across each edge. Every closed walk has length at least two. Composing the three-color inequality relation twice gives the full relation; therefore every closed walk admits a return to any starting color. Nevertheless no global assignment exists, since K_4 needs four distinct colors.

This is not claimed to be a Ramsey-derived frame. It refutes the general inference from relational loop closure to a global section. For nonbijective obligations, one must retain branch choices and their shared constraints, or prove a stronger exact interface theorem.

## Scope of the perspective shift

Holonomy here belongs to the choice diagram, not automatically to cycles in the graph being constructed. A root change in an already supplied full carrier merely transports known data; it does not by itself produce a new incompatibility certificate. Counts or unlabelled isomorphism classes cannot replace the named return condition without a separate descent theorem.

The useful next target is source-derived reversible propagation on complete boundary choices, especially at maximizing capacity states. Where it exists, holonomy gives an exact compatibility test and can turn failure of local maxima to glue into a quantified capacity loss. Where it does not exist, the transport assumption fails explicitly and must not be repaired by averaging.
