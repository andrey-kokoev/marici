# EXTREMAL: support multiplicity and inter-type wiring

Parent: EXTREMAL-13–16 under ROUTE-EXTREMAL. These claims keep full base supports, unlike the disproved pair-witness reduction. Let H be a matched bipartite base on 2K vertices with α(H)=K. For independent S put c_H(S)=K−α(H−S).

## EXTREMAL-17 — A full support type S occurs at most c_H(S) times in any legal exterior (proved)

Any exterior vertex must have nonempty base support: an empty support would join a K-independent base shore. Two exterior vertices with the same nonempty S cannot be adjacent, since they have a common base neighbor. Thus all m_S vertices of this type are independent and can join a maximum independent set of H−S. Legality implies m_S+α(H−S)≤K. Hence m_S≤c_H(S). This holds for the full support, not merely a selected pair witness.

More generally, for any selected exterior vertices whose supports pairwise intersect, all edges among those vertices are forbidden. Their number plus α of the residual after the union of their supports must be at most K. No bounded size of this selected family is assumed.

## EXTREMAL-18 — Type multiplicity bounds, degree capacities, and consistent pair tests suffice for completion (refuted)

Claim: if full independent supports obey EXTREMAL-17, all base degree capacities, all singleton/pair residual tests (allowing forced edges), and the required-edge graph is triangle-free with no forbidden required edge, an exterior completion exists.

Counterexample: take H as two disjoint C₆, labeled a₀,…,a₅ and b₀,…,b₅, and K=6. Choose three distinct supports

    S₁={a₀,a₃,b₀,b₃},
    S₂={a₀,a₃,b₂},
    S₃={a₀,a₃,b₅}.

All are independent. Their capacities c_H are respectively 2,1,1; each is used once. Every base degree starts at two and can take up to four exterior contacts; no vertex gets more than three. All exterior edges are forbidden by their common contacts a₀,a₃.

For S₁ alone the residual has independence four; for S₂ or S₃ it has independence five. Every pair of supports leaves residual independence four: in the first cycle deleting {a₀,a₃} leaves two edges (capacity two); in the second, deleting {b₀,b₂,b₃}, {b₀,b₃,b₅}, or {b₂,b₅} also leaves capacity two. Thus all pair loads equal six and no edge is forced. The union of all three supports leaves second-cycle vertices b₁,b₄, which are nonadjacent, and first-cycle capacity two. Residual independence is still four, so all three exterior vertices plus the residual give seven. No exterior edge can break this set. Completion is impossible although all proposed tests pass.

## EXTREMAL-19 — Whenever full support types admit a completion, they admit one with complete-or-empty blocks between types (refuted)

This proposes that multiplicities and one binary choice per support-type pair suffice. It is false even when every base degree capacity and every support-type capacity is saturated.

Take three index groups i=0,1,2. In each group put two left vertices L_i and two right vertices R_i. The base H has every edge L_i−R_j for i≠j and no edges within an index group. It has 12 vertices, K=6, degree four, a perfect matching, and independence six. Let S_i=L_i∪R_i (four independent vertices). Use two exterior vertices of each support type. Removing S_i leaves two disjoint K₂,₂, so c_H(S_i)=2 and each type saturates its bound. Every base vertex gets two exterior contacts, saturating degree six.

Let the exterior pairs be U={u₀,u₁}, V={v₀,v₁}, W={w₀,w₁}. Install the matchings u₀v₀,u₁v₁; v₀w₀,v₁w₁; w₀u₁,w₁u₀. This is a six-cycle. It is triangle-free, and distinct types have disjoint supports, so no base–exterior triangle occurs.

An independent exterior group using one type has at most two vertices and residual capacity four. A group using exactly two types has at most two vertices, since the cross matching gives maximum independent size two on their four vertices; its residual is the unused type's four independent base vertices. A group using all three types leaves no base vertices and has size at most three. Thus the full graph is legal with α=6.

Now require complete-or-empty blocks. For any two types an empty block leaves all four exterior vertices independent with the four remaining base vertices, giving size eight. Thus every block must be complete. The resulting complete tripartite exterior contains a triangle. No complete-or-empty completion exists.

The crucial data are which individual vertices are matched across type interfaces. Passing to a type count loses those data. Different cross matchings can use the same margins, yet only compatible choices avoid an exterior triangle.

## Consequence for the extremal route

The singleton-type capacity bound is valid and removes repeated-type overloads. It neither decides shared-support overloads across distinct types nor permits uniform wiring between disjoint types. An extremal bound or attaining construction must account for both effects. These are fixed-base conclusions; no unrestricted Ramsey threshold changes.
