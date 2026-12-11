# Four cyclic pair-mask lemmas

An outside label with pair omission mask `ij` misses hubs `i,j` and contacts every other hub. The cyclic order is on the hub **labels**. It does not install a cycle of hub contacts.

### Lemma 1 — Cyclic mask inventory

Put `h ≥ 2` hubs in cyclic order and act by translation modulo `h`. Each distance `1 ≤ d < h/2` gives one orbit of `h` unordered pair masks. If `h` is even, distance `h/2` gives one orbit of `h/2` masks.

**Proof.** Translate a pair of distance `d` to `{0,d}` (choosing the starting endpoint). A translation fixing this unordered pair either fixes both endpoints, hence is the identity, or interchanges them. Interchange requires `2d = 0 mod h` and the translating element `d`. Thus the stabilizer has order two precisely for opposite pairs. Apply orbit–stabilizer.

### Lemma 2 — Unique cyclic twelve-mask parent

On six hubs with a fixed cyclic order, there is exactly one rotation-invariant choice of twelve distinct pair masks. It uses every distance-one and distance-two pair and no opposite pair.

**Proof.** The three mask orbits have sizes 6, 6, and 3. An invariant subset is a union of whole orbits. Only the first two together have size twelve. The three omitted pairs therefore form the opposite matching.

### Lemma 3 — Two rotation orbits, one parent orbit

Make the six hubs independent and install one independent outside label per mask in Lemma 2. Under rotations the installed masks form two orbits. Under the full split-preserving parent group they form one. Restoring a low hub with exactly one outside contact gives a single restoration orbit and child count 6389, where count means the number of independent sets including the empty set.

**Proof.** The omitted matching is a partition into three pairs. Its full stabilizer permutes these pairs and independently exchanges the endpoints in each pair. Each installed mask takes one endpoint from each of two different matching pairs, so these actions are transitive on installed masks. They extend to the outside labels by transporting their distinct masks. For marked mask `ij`, triangle exclusion and minimum degree three force the new hub to contact its mask owner and hubs `i,j`. These moves are legal by the [six-hub one-contact construction](ramsey_three_missing_pair_diagonal.md). Each hub has mask degree four, so the trace formula gives `6237 + 2·(6·16) − 2·(16+4) = 6389`.

### Lemma 4 — Exact cyclic-reference correction

Keep six independent hubs and twelve distinct pair masks, but do not require rotation invariance. Let `d_h` count masks containing hub `h`. For one-contact restoration at a present mask `ij`, the child trace is

```
6389 + 2 Σ_h (2^d_h − 16)
     − (2^d_i + d_i − 20) − (2^d_j + d_j − 20).
```

**Proof.** For this family the named hub-blade sector sum is `6237 + 2 Σ_h 2^d_h − (2^d_i + d_i) − (2^d_j + d_j)`, as derived in the [three-missing-pair lemma](ramsey_three_missing_pair_diagonal.md). Subtract its value at the cyclic reference `d_h=4` for all six hubs. The first correction records all six singleton terms; the two subtracted corrections record the marked endpoints. The identity concerns the child total, not the trace after a named deletion.

**Example.** With masks `12,23,45` omitted and mask `16` marked, the degree vector is `(4,3,4,4,4,5)`. The bulk correction is `2·(104−96)=16`. The endpoint corrections are 0 and 17. The child total is `6389+16−17=6388`.
