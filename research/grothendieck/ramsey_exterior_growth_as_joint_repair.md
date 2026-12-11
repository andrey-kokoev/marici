# Exterior growth is simultaneous repair of tight residuals

This makes explicit the connection to E_K. The minimum-cover repair fact and exact residual condition are already in ledger 4418; the matching-slot repair program alone is not identified with this extension problem.

## THR-16 — Exact source-defined one-exterior-vertex extension criterion (proved)

Fix a named matched bipartite base H of order 2K and a legal exterior Q with all current contacts installed. Thus G=H∪Q is triangle-free with α(G)≤K (and α(G)=K because a base shore survives).

A proposed new exterior vertex x contacts A⊆V(H) and B⊆V(Q). Triangle avoidance is equivalent to: A independent in H, B independent in Q, and A∩N_H(B)=∅. All edges from x are then fixed by A,B.

For each independent J⊆V(Q)\B let H_J=H−N_H(J). The source is legal, so |J|+α(H_J)≤K. Independent sets containing x have maximum size

    1 + max_{J independent in Q−B} (|J|+α(H_J−A)).

Therefore the new graph is legal iff, in addition to triangle avoidance,

    α(H_J−A) ≤ K−1−|J|  for every independent J⊆Q−B.

Only tight source groups, those with |J|+α(H_J)=K, need repair: every nontight group remains safe under deletion. For a tight group the exact requirement is that A∩V(H_J) hit every maximum independent set of H_J. Equivalently A∩V(H_J) must be contained in no minimum vertex cover of H_J. This follows by complementing a maximum independent set disjoint from A. H_J is bipartite, so its independence number and minimum covers can be expressed through maximum matching; no fixed matching witness must serve all J.

For fixed B this is one independent-transversal problem on the permitted base H−N_H(B): use all maximum independent sets of every tight H_J for J avoiding B, restricting each required hit set to the permitted vertices. An empty required set forbids this B. Choose one common independent A meeting every required set. Contacts B remove some groups from consideration but also forbid base contacts; they cannot be optimized independently of A.

The union of constraints is exact for one existing assignment. It is not asserted to be the GA-MATCH integer slot-repair program or its LP. Multiple residuals can require different matching witnesses; only the installed A,B must agree.

## Why fixed-parent failure is not a threshold exclusion

Every legal exterior can be built by deleting and restoring its vertices while retaining its base. Every intermediate induced graph remains legal and keeps a K-independent shore. Thus the criterion covers all forward growth paths if all eligible bases and all source exteriors are retained. To exclude exterior size e+1 globally it suffices to show failure for every size-e legal exterior over every eligible base. Failure for a chosen source proves only its nonextendibility, not that e=E_K. A family-level source equivalence preserving this criterion would be valuable; neither the raw criterion nor a rank-count collision supplies it.

## Relation to the parked conjectures

GA-MATCH-06 concerns circuit update, 33 one failed classifier's bounded witnesses, and 34/35 auxiliary repair integrality. None is needed for THR-16. Connecting 34/35 to E_K would require a reduction preserving the joint choice of A,B and every tight residual. No such reduction is established. Keep their mathematical statuses open but mark them parked pending this relevance link.
