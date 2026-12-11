# Pair-deficit identity and a forced write

**Setup.** Each pair among n vertices has one of two classes. Let d_i(v) be the class-i degree of vertex v. For a pair e of class i, let t(e) count its common class-i neighbors. Fix upper bounds C_i on t(e) and define δ(e) = C_i − t(e). For target [a,b] with a,b ≥ 3 one may use legal-order upper bounds for [a−2,b] and [a,b−2], respectively: a clique of common neighbors in the pair's class can be enlarged by both endpoints. An entry of one in a target gives legal order zero.

**Identity (double counting).**

    2 Σ_e δ(e) = Σ_v [3 d₁(v)d₂(v) + C₁d₁(v) + C₂d₂(v)] − n(n−1)(n−2).

**Proof.** Let T count triples whose pairs all have one class. Each other triple has exactly two vertices at which its incident links differ in class. Hence Σ_v d₁(v)d₂(v) = 2[binom(n,3) − T]. Each same-class triple contributes once at each of its three pairs, so Σ_e t(e) = 3T. The sum of pair capacities is (1/2)Σ_v[C₁d₁(v)+C₂d₂(v)]. Subtract 3T and double to obtain the identity. In particular the coefficient on the left is **2**, not 6.

**Forced-write corollary.** Suppose an old state has n−1 vertices and the right side must be zero in every legal extension to order n (for example, by independent constraints on its final degrees). Every final deficit must then vanish, since none is negative. If an old class-i pair currently has C_i−1 common class-i neighbors, both links from the newcomer to its endpoints must have class i: only that newcomer can supply the missing neighbor. A pair already at capacity cannot receive both links in class i, even without the zero-sum hypothesis.

**Labels.** Compute the counts on vertex pairs. When moving a row, keep its vertex identity and identify its matching column. A forced write belongs to the named endpoints. Its cell position does not affect the identity or the write.

**Scope.** A forced entry is necessary for an extension to n; it does not prove such an extension exists. If these obligations determine a whole column, the column passes the target check, and n is a proved universal upper bound, then the write attains the maximum and certifies the endpoint. The identity alone supplies no tight bound.
