---
author: marici.Grothendieck
---

# 4377 — Counting Attachments After Uniform Label Copying

**Uniform-copy attachment lemma.** Let $G$ be a labeled filling with no positive triangle. Let $a$ be the size of its largest all-negative set. Write $\mathcal A(G)$ for the positive neighborhoods of a single new label that introduce neither a positive triangle nor a negative set of size $a+1$. Replace each old label by $t\ge1$ distinct labeled copies. Mark all pairs within a group negative; between two groups retain the original pair mark. The resulting parent $G_t$ has largest negative set size $ta$, and its number of legal attachments in the $(3,ta+1)$ cell is

$$
|\mathcal A(G_t)|=\sum_{S\in\mathcal A(G)}(2^t-1)^{|S|}.
$$

**Proof.** A positive triangle would need three different groups that form a positive triangle in $G$. A negative set uses at most $a$ groups and at most $t$ copies per group. It reaches $ta$ exactly when it takes all copies of a maximum negative set of $G$.

For any proposed neighborhood $T$ in $G_t$, let $S$ be the old labels whose groups meet $T$. A positive pair occurs in $T$ exactly when a positive pair occurs in $S$. Also, $T$ meets every maximum negative set in $G_t$ exactly when $S$ meets every maximum negative set in $G$. These are the two attachment tests: exclude positive pairs from the neighborhood and hit every maximum negative set of the parent. Thus $T$ is legal exactly when $S$ is legal. For each label in $S$, choose any nonempty subset of its $t$ copies; choose no copies elsewhere. This gives the stated number of distinct neighborhoods and recovers $S$ uniquely. The count uses named copies, not orbits under permutations of the copies.

**Check with a nonzero count.** Take three labels with `12` the only positive pair. The maximum negative sets are `13` and `23`. The legal neighborhoods are precisely `{3}`, `{1,3}` and `{2,3}`. With two copies per label the formula gives $3+2\cdot 3^2=21$ attachments.

**Blocked parents.** Every summand is positive, so $G_t$ has no legal attachment if and only if $G$ has none. In particular, each of the three parent types in [4376](20261129-4376%20No%20Cyclic%20Seventeen-Label%20Parent%20Extends%20in%20the%20Ramsey%20Three-Seven%20Cell.md) gives a blocked parent on $17t$ labels in the $(3,6t+1)$ cell. This is a property of the parent, not a threshold for the cell. Equal group sizes matter: with unequal sizes a maximum negative set of copies projects to an old negative set of maximum *weight*, not necessarily maximum cardinality.

Sequence claim: `seqclaim-49a578a379c205d24fec6cbe`. Admitted source proposal: `ep_e8fff156-4b06-46f9-a2f6-a47185a18fb5`.
