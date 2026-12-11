# GA-MATCH: one-step conjectures from generic exterior matching

Parent: THR-14 in the [Ramsey conjecture net](../chatgpt/ramsey/ramsey_eight_check_conjecture_net.md). Family/tag: `GA-MATCH`. These are explicit claims, not task labels. Refuted claims remain in the family. No open claim is used as a theorem.

## Common definitions

Fix a triangle-free named core H and processed slots with specified accepting sets. Real arms have independent accepting sets; auxiliary universal slots need not. Put a distinct indeterminate at each accepting incidence to obtain a generic slot matrix F over a rational function field. For T⊆V(H), let r(T)=rank(F_T) and δ(T)=|T|−r(T). Let Δ be the maximum δ(T) over independent T, including the empty set. An added slot S uses fresh independent coefficients. Unless stated otherwise, a slot addition does not change the graph's target K or its arm-count bookkeeping. The graph interpretation with d arms and s=K−d universal slots requires α(H)≤K−1 and d≤K.

### GA-MATCH-01 — Every independent circuit decodes to an independent (K+1)-set in the joined graph

Status: **proved** under the graph interpretation above. For an independent matroid circuit C, Hall's theorem and minimality give |N_slots(C)|=|C|−1. The s universal slots are all neighbors. Thus C and the d−h(C) arms missing C have size |C|+d−h(C)=K+1. All these vertices are mutually nonadjacent. A failure to decode such a circuit would contradict this identity.

### GA-MATCH-02 — Maximum slot deficiency equals the excess over K in the joined graph

Claim: under the graph interpretation, Δ=max(0,α(G)−K). Status: **proved**. Hall deficiency gives δ(T)=max_{U⊆T}(|U|−h(U)−s), including U empty. Maximizing over independent T is equivalent to maximizing over independent U, since independence is hereditary. Independent sets avoiding the root have maximum size max_U(|U|+d−h(U)); sets containing the root have size at most K. Substitute d+s=K.

### GA-MATCH-03 — A new slot raises rank on T exactly when it meets a vertex whose deletion preserves old rank

Claim: r_new(T)=r(T)+1 iff some v∈T∩S has r(T\{v})=r(T); otherwise the rank is unchanged. Status: **proved** for fresh generic coefficients. A new row increases rank precisely when it is nonzero on the old column-dependence kernel. Coordinate v is nonzero on some kernel vector exactly when its column is dependent on the other columns. Independence of the fresh coefficients prevents cancellation. This includes dependent and independent T, not just previously fully matchable sets.

### GA-MATCH-04 — One legal slot reduces Δ exactly when it hits every maximum-deficiency repair set

For Δ>0 define R(T)={v∈T:r(T\{v})=r(T)} for independent T with δ(T)=Δ. Claim: adding an independent support S reduces Δ iff S meets every such R(T); then it reduces Δ by exactly one. Status: **proved** from GA-MATCH-03: all deficiencies decrease by at most one and never increase. The same S must hit every repair set.

### GA-MATCH-05 — Δ independent supports always suffice whenever Δ universal slots suffice

Status: **refuted**. Take H=K₂ and no processed slots. Independent sets are empty or singletons, so Δ=1. A universal slot repairs both singletons. An independent support cannot contain both endpoints, so one legal arm does not. Two singleton supports suffice. This is an abstract slot-repair counterexample, not a fixed-K Ramsey extension: slot and graph budgets must be distinguished.

### GA-MATCH-06 — Every new circuit is contained in the union of at most two old circuits

Claim: after adding one generic slot, every circuit of the new column matroid is contained in C₁∪C₂ for old circuits C₁,C₂, permitting C₁=C₂. Status: **open in this packet**. This proposes a precise restriction on obstruction migration under a one-row rank increase. A new circuit not covered by any two old circuits would refute it. No proof by circuit inspection has been supplied here.

### GA-MATCH-07 — Maximum deficiency is additive across disjoint core components even with shared slots

Status: **refuted**. Let H be two isolated vertices u,v and give one slot accepting both. Each one-vertex component has Δ=0 using that slot. Their union has rank one and Δ=1. Shared slots cannot be counted independently. The weaker inequality Δ(H)≥Σ Δ(H_i) holds when each restriction uses the same slot set: rank of a union is at most the sum of restricted ranks, and independent component sets can be united.

### GA-MATCH-08 — Incidences that are individually removable can all be removed together

Claim: if deleting each incidence separately preserves matchability of all independent core sets, deleting all of them preserves it. Status: **refuted**. One core vertex and two accepting slots suffice. Either incidence can be removed with no change; removing both destroys its singleton image. This refutes batch pruning from individual redundancy tests.

### GA-MATCH-09 — Equality of matchable independent-set families preserves every named arm continuation

Status: **proved previously**, not a new compression theorem. For two states on the same H, equality of their families M implies equality after any identical sequence of independent supports, and hence the same acceptance verdict. The update reads only old M: add X when some v∈X∩S has X\{v}∈M. See [matchable-set interface](ramsey_finish_matching.md). The converse and equivalence under arbitrary core edits are not asserted.

### GA-MATCH-10 — A bounded integer specialization preserves every generic minor's nonvanishing

Let M₁,…,M_q be all nonzero square minors of the generic incidence matrix and let D=Σ deg(M_i). Claim: there is a choice of every incidence coefficient from {1,…,D+1} preserving every nonzero minor. Status: **proved existence**, not an efficient construction. Their product is a nonzero polynomial of degree D over Q. A nonzero polynomial of total degree D cannot vanish on the entire Cartesian grid of D+1 distinct values per variable. Identically zero minors remain zero. If the list is empty, all ranks are zero and specialization is immaterial. D can be very large; this does not vindicate unit coefficients or prove compactness.

### GA-MATCH-11 — Maximum core degree bounds the size of an independent slot circuit

Concrete claim: every independent circuit has size at most Δ_graph(H)+1, for independent arm supports. Status: **refuted**. Take an edgeless core of q≥2 vertices and q−1 arms, each supported on every core vertex. The generic slot matroid is uniform of rank q−1; the whole q-set is its circuit. Core maximum degree is zero. Thus bounded core degree alone gives no uniform circuit-size bound. This is an abstract slot configuration; it does not claim a legal target graph.

### GA-MATCH-12 — Residual matching size is the highest nonzero exterior grade of its generic bipartite map

For a residual bipartite base H_J, form its bipartite adjacency map B_J with a distinct variable per edge. Claim: ν(H_J)=max{r:Λ^r B_J≠0}. Status: **proved** by the minor–matching monomial correspondence. Consequently the exact exterior condition is |J|+|V(H_J)|−max{r:Λ^r B_J≠0}≤K for every independent exterior J. This is one map per residual; no compression across J is asserted.

### GA-MATCH-13 — At fixed K, extending by a real arm replaces a universal slot rather than adding a free slot

Claim: with d<K, the correct slot model for d+1 arms is obtained from the d-arm model by replacing one of its K−d universal slots by the new independent support. Status: **proved** by s=K−d. Therefore the new matching family is contained in the old one (under the natural slot identification); a graph extension at fixed K cannot be treated as the unrestricted repair operation of GA-MATCH-03. During processing for a fixed final d, by contrast, s is held fixed and appending the next of those d slots is the update of THR-14.

### GA-MATCH-14 — Simultaneous incidence relabeling transports all matching defects and arm continuations

Claim: a core isomorphism together with a slot bijection carrying every accepting incidence to its counterpart transports M, circuits, δ, Δ, and every correspondingly relabeled future arm sequence. Status: **proved**. It permutes rows, columns, and formal variables; minors change only by permutation and signs. Core independence and legal supports transport as well. Equality of scalar ranks without such a correspondence is not the assertion.

## What this family does not establish

Neither generic matrix representation nor the bounded specialization proves a smaller exact predecessor state. Abstract repair slots and actual graph extensions have different budgets (GA-MATCH-13). The remaining circuit migration claim GA-MATCH-06 is explicit and unproved here. No new value of E_K or Ramsey threshold is asserted.
