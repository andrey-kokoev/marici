# One live restoration separates the parent under named deletion queries

**Lemma.** Let P be a named parent and let one permitted restoration add a fresh hub c without changing old contacts. Hold that restoration fixed. Suppose all named independent deletions on old labels are legal queries and their domain is observable (or allow arbitrary deletions and return their counts). The undeleted count and deletion observations of order at most two recover the entire old contact relation. This applies to any live six-hub parent for this observation protocol. It does not require all two-contact restorations to be permitted.

**Proof in the blade algebra.** On the child's exterior algebra let N_i be the occupancy projector, E_i=1−N_i and K the independent-blade projector. Write B(D)=Tr(K ∏_{i∈D} E_i); these old-label deletions retain c. For distinct old labels i,j, multiply out the commuting idempotents:

```
B(∅) − B({i}) − B({j}) + B({i,j}) = Tr(K N_i N_j).
```

The right-hand side is zero for an edge. For a nonedge it is positive: at least the named grade-two blade on i,j survives. Thus arbitrary deletion counts suffice even without legality flags. In the independent-only protocol, a missing pair deletion itself identifies an edge: restoration legality was fixed first, both singleton deletions are allowed, and independence of the deletion is the sole remaining query gate. No value for a rejected deletion is used. Old contacts do not change when c is added. Under one fixed bijection the reconstructed pair projectors transport by the induced outermorphism, so equal observations force the same transported parent graph.

**Consequence.** Parents with at least one legal restoration cannot merge with inequivalent parents if the state preserves all these named observations and legality. A parent with no legal restoration is distinguished from any live parent by the restoration domain alone. Dead parents with the same empty domain are not separated by this argument. A more restrictive protocol that reports only baseline hits, discards the deletion marks, or suppresses some pairs for another reason need not separate even live parents: the proof uses a named pair count or an unambiguous deletion gate. This lemma does not classify which parents are live or predict baseline holes.

Related: [unrestricted pair-attachment separation](ramsey_named_pair_blade_separation.md). The probe here is deletion after **one** permitted attachment, not the freedom to install any pair as a new support.
