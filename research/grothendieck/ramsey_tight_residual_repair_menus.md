# Tight-residual repair menus: exactness and failed pairwise compatibility

Parent: THR-16. Family/tag: `EXTERIOR-MENU`. Fix a named matched bipartite base H of order 2K and a legal exterior Q, with all source contacts installed. A new exterior vertex chooses exterior contacts B independent in Q and base contacts A independent in the permitted domain D_B=V(H)\N_H(B).

For each independent J⊆Q\B with |J|+α(H_J)=K, where H_J=H−N_H(J), define its menu M_J as the inclusion-minimal independent sets C⊆D_B∩V(H_J) such that α(H_J−C)<α(H_J). The empty menu means no permitted repair. Menus retain named vertices; the graph H and domain D_B are part of the interface.

## THR-17 — Singleton/pair menus give an exact interface for one exterior addition (proved)

Every member of M_J has size at most two. A legal base support A repairs all tight residuals iff for every J some C∈M_J is contained in A.

Proof of the size bound: in a bipartite residual take any maximum matching. A minimum vertex cover selects exactly one endpoint of each matching edge and no unmatched vertex. Covering the remaining edges imposes binary clauses on these endpoint choices. The formula is satisfiable by König's theorem. Requiring a set C to be contained in a minimum cover adds unit requirements. A satisfiable binary formula made inconsistent by units has an inconsistent subcollection of at most two units: implication paths producing a variable and its negation originate in at most two added units. Requiring an unmatched vertex already fails with one unit. Hence if C is contained in no minimum cover, some subset of size at most two is contained in no minimum cover. Subsets of an independent permitted C are still independent and permitted. The complement relation between minimum covers and maximum independent sets shows that precisely these sets lower α. This uses the minimum-cover repair fact already recorded in ledger 4418.

Finally, if A repairs a residual, A∩V(H_J) contains a minimal repair C. Conversely deletion of any superset of C still lowers α. Apply THR-16 simultaneously for all J. No assertion of bounded menu count is made.

## THR-18 — Equal named menus impose identical obligations regardless of residual size or name (proved)

For the same H and permitted domain, equality of M_J implies equality of the predicate 'A contains a member of M_J' on all legal A. Thus duplicate menus can be merged for the current extension decision. This forgets which residuals generated them; it does not establish their behavior after a further exterior addition.

## THR-19 — Implication between two single-menu obligations is exactly certificate subsumption (proved)

For legal certificate menus M,N on the same domain, every independent A satisfying M satisfies N iff for every C∈M there exists E∈N with E⊆C. Necessity: test A=C, which is itself independent and permitted. Sufficiency: a support containing C also contains E. The empty-menu cases obey the same rule. Thus implication is stronger than literal menu inclusion, but requires no extra search through residual graphs. For conjunctions of several menus, the corresponding redundancy question can have additional joint constraints; this lemma does not replace that by pairwise subsumption.

## THR-20 — A fixed-B menu interface is closed under subsequent exterior growth (open)

Precise claim: fix the same named H,Q,K,B. Two legal source assignments with the same permitted domain D_B and the same menus indexed by each independent J⊆Q\B (including whether J is tight) permit the same future named exterior continuations after adding the same successful A,B vertex. A refutation requires two such sources and a continuation with different verdicts, not merely different contacts.

The preceding proofs establish only the current verdict. New independent groups may change both residual matching rank and which residuals are tight, so no update theorem follows from THR-17 or THR-18. No matching pair of sources proving failure has been supplied here; the claim stays open.

A different, stronger input specification is vacuously sufficient: recording D_B for every independent B includes every singleton B={z}, recovering N_H(z). That is the noncompressive recovery of GA-MATCH-39, not a proof of the fixed-B claim.

## THR-21 — Pairwise compatible source-generated repair menus have a common legal support (refuted)

This makes the previously vague 'source structure restricts compatibility' proposal falsifiable. Claim: if each pair of menus from one legal source and one B can be satisfied by a common independent support, all its menus have such a support.

Counterexample: K=5. Let H have shores L={l₁,…,l₅}, R={r₁,…,r₅}, with all cross edges except the five diagonal pairs D_i={l_i,r_i}. Let the exterior Q be a five-cycle on z₁,…,z₅, with z_i contacting precisely D_i. Take B empty.

The source is triangle-free: Q is a five-cycle, each D_i is independent, and supports for different exterior vertices are disjoint. Every independent J in Q has j≤2. Its residual is the crown on 5−j≥3 indices, with independence number 5−j. Thus every such J is tight and the source has α=5.

In each residual, the minimal independent repairs are exactly the diagonal pairs D_i whose indices are not in J. A singleton does not lower independence: the opposite full shore survives. Any independent set is either within a shore or one diagonal pair. A shore-contained set cannot repair the empty-group residual H; a diagonal pair lowers a residual crown of at least three indices by one. Thus M_J={D_i:i∉indices(J)}.

Any two independent groups J,J' have a union of at most four indices. Choose an index outside their union. Its D_i satisfies both menus. Nevertheless there is no support satisfying all menus: the empty-group menu forces the support to contain some D_i, and in this crown no further vertex can be added to D_i independently. The singleton group {z_i} has a menu excluding D_i. Therefore no legal new vertex with B empty exists, despite pairwise compatibility of every source-generated menu.

The failure is specifically for B empty, not for all extensions of this graph. The source has 15 vertices; no order-wide Ramsey exclusion follows.
