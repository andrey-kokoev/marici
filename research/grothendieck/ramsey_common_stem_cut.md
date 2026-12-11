# A one-label cut for the common-stem decoder

Work with named sets, equivalently the coordinate supports of unsigned basis blades. Fix k≥3 and r=k−1. For a uniform family H of positive rank, D(H) consists of the pairs u,v such that H contains both T∪{u} and T∪{v} for a common stem T. Let F_j(G) be all independent j-sets. Delete x, put U=V−{x}, A=F_r(G), and split A into A0={a in A:x not in a} and Lx={a−{x}:x in a in A}. Lx is the coordinate support of the contraction I_x(A). Then

    D(A)|U = D(A0) ∪ D(Lx).

For endpoints in U, a certifying stem either avoids x, or contains x. In the latter case erase x from both completing blades. Both cases reverse directly. The pairs that lose *every* certificate are exactly D(Lx) minus D(A0). For a minimal input this is the exact correction needed to restore inherited contacts. For a nonminimal input the formula speaks only about decoded pairs, not all graph edges.

Let B=F_(r−1)(G[U]), and B_avoid(S)={b in B:b∩S is empty}. Then Lx=B_avoid(N_G(x)). If a new label y is attached to U with support S, its limiting family is precisely A0 ∪ {b∪{y}: b in B_avoid(S)}. This is a set update, not a legality test. Choosing S=N_G(x) recovers the old family up to renaming. Choosing S empty returns all of B as the link of y; this can be an inadmissible extension, so it is a readout for the unrestricted family update only.

On U, B is the disjoint union of the lower shadow of A0 (delete any one label from an A0 member) and all inclusion-maximal independent sets of size r−1. Indeed a set in B outside the shadow cannot take another vertex and stay independent. One must not replace B by the shadow without checking that the second term is empty. If U's actual graph is known, B can of course be computed from it. These identities isolate immediate cut data; repeated cuts require a further closure argument.
