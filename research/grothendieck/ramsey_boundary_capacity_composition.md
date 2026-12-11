# Boundary capacity composition: preserve compatibility before maximizing

Parents: ROUTE-EXTREMAL, ROUTE-GROWTH, CAT-CUT, LEM-ACT. These are symbolic separator identities and their capacity consequences. The separator calculation is standard; no novelty claim is made for it. The purpose is to distinguish an attainable capacity rule from separately maximized bounds. No checker or search was run.

## Source conditions

Take two finite families of actual triangle-free graph pieces G_L and G_R. They share exactly a named boundary B with the same complete induced edge assignment H_B. Their interiors I_L and I_R are disjoint. Gluing identifies equal boundary names, keeps every recorded incidence, and installs no edges between the two interiors.

This last condition is essential. The result does not permit future contacts to a hidden interior. Boundary response data summarize a sealed component for this specified composition; they do not replace its actual installed supports or its stored realizing graph.

For every independent subset S of H_B define

    p_i(S)=α(G_i[I_i \ N_(G_i)(S)]).

This counts the largest independent interior group compatible with selecting exactly S on the boundary. Also record d_i(b)=|N_(G_i)(b)∩I_i| for each named b∈B, and q_i=|I_i|. Boundary names, the boundary graph, profiles, and actual realizing pieces remain distinct data.

## LEM-CAP-COMP-01 — Exact boundary compatibility

All triangles of the glued graph lie in a single piece: a triangle meeting both interiors would require a forbidden cross-interior edge. Hence the glue is triangle-free.

Every independent set has a unique intersection S with B. Its two interior parts can be chosen independently once S is fixed. Therefore

    α(G_L∪_B G_R)=max_(S independent in H_B) [|S|+p_L(S)+p_R(S)].

Boundary degrees are

    deg_G(b)=deg_(H_B)(b)+d_L(b)+d_R(b).

Interior degrees do not change. Consequently the independence cap K holds exactly when p_L(S)+p_R(S)≤K−|S| for every independent S. Degree caps, if retained as an additional necessary filter, require d_L(b)+d_R(b)≤K−deg_(H_B)(b). They follow from triangle-freeness and the full independence cap, but they can reject candidate pairs earlier.

Both directions are constructive: a violating profile coordinate supplies an independent-set witness by taking attaining groups in each piece; a compatible pair of realizing pieces glues to a legal graph. This is not a claim that arbitrary numerical profiles have realizations.

## LEM-CAP-COMP-02 — Exact capacity composes before maximization

Let a boundary state s consist of the named boundary graph, p, and d. Within each supplied source family let c_i(s) be the largest interior order q_i of a piece realizing s, with an actual attaining piece retained. Unrealized states are excluded. Let R_K(s,t) be the compatibility relation from LEM-CAP-COMP-01.

The largest order in this assembly family is exactly

    C_K=|B|+max_(R_K(s,t)) [c_L(s)+c_R(t)].

If there is no compatible pair, the family has no legal assembly. The upper bound follows by decomposing any assembly. Attainment follows by gluing the stored pieces maximizing a compatible pair. No graph is assembled by substituting a witness for a full support.

The same rule applies to several sealed interiors: add their response profiles, degree contributions, and orders, and retain the shared boundary once. Grouping does not change these sums. Internal maximization is safe only while the boundary state remains indexed; a scalar maximum can discard the state needed by the next component.

## LEM-CAP-COMP-03 — The loss in a scalar bound is a compatibility loss

Put u_i=max_s c_i(s). The scalar upper bound U=|B|+u_L+u_R is attained iff some maximizing left state is compatible with some maximizing right state.

If compatible pairs exist, the exact deficit is

    U−C_K = min_(R_K(s,t)) [(u_L−c_L(s))+(u_R−c_R(t))].

This follows by subtracting the exact capacity maximum from U. Thus a strict bound can come from misaligned maximizing states, not from unused local numerical capacity. An exclusion proof can show that every compatible pair must pay a positive loss. A construction must supply a pair attaining the claimed loss.

This is an exact optimization identity, not yet a way to compute the local capacity functions from a smaller summary.

## LEM-CAP-COMP-04 — Where predecessor data enter

If both interiors are nonempty in a legal assembly, then p_L(∅)+p_R(∅)≤K and both terms are positive. Each interior is therefore a triangle-free graph of allowance at most K−1. Its actual core graph is predecessor data; its boundary attachments still require proof. Scalar predecessor orders alone do not specify p_i(S) or boundary degree contributions.

The universal root decomposition is a special case. Take B=N(v), with d=|B|≤K, left interior {v}, and right interior the nonneighbor core H. The boundary is independent. The left profile is

    p_L(∅)=1; p_L(S)=0 for nonempty S⊆B.

The compatibility equations become

    α(H)≤K−1,
    |S|+α(H−N_H(S))≤K for every nonempty S⊆B.

If core point x has full boundary support S_x, and X_J={x:S_x⊆J}, the second line is exactly

    α(H[X_J])≤K−d+|J| for J proper in B.

Thus the earlier label-cut conditions are not additional analogies: they are the boundary compatibility law specialized to the root separator. Every graph has this decomposition. The unresolved task is to obtain the necessary boundary capacity functions from predecessor structure without merely retaining and searching every candidate attachment.

## Categorical, Gentzen, and blade readings

- The composition is a compatibility relation between realized boundary states, not an unconditional Cartesian product. Additive capacity must be maximized over that relation.
- Each profile inequality can reject an incompatible pair of states. Gentzen cut can propagate these rejections and conditional requirements. A positive capacity claim must retain a realizing state choice, not only the absence of a short contradiction.
- The gluing law for independent sets comes from selecting disjoint coordinate blades in the two interiors with a common boundary choice. A graded tensor product represents their independent choices; the shared boundary is counted once. Maximizing independent-set size is a max-plus readout of the retained support, not cancellation in a scalar sum of blades.
- Boundary degree and independence profiles describe this sealed gluing operation only. They are not asserted to be a closed state for arbitrary edge rewrites, new internal contacts, or root changes.

## Target now exposed

A useful predecessor theorem must do one of two things with the same boundary states: construct a compatible pair attaining the capacity, or prove a minimum positive compatibility loss. A sharp local bound without a realizable compatible maximizing state is insufficient.

No unrestricted threshold is changed. The exact composition theorem covers the specified assembly families, and the root specialization covers the form of every rooted candidate. Neither supplies a compact capacity function or a universal rule for its attaining states.
