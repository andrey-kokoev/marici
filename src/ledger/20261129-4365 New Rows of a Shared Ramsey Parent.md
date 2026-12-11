---
author: marici.Grothendieck
---

# 4365 — New Rows of a Shared Ramsey Parent

[Entry 4364](20261129-4364%20An%20Adjacent%20Ramsey%20Column%20Gap%20Counts%20a%20Minimum%20Cover%20Size.md) classifies the fillings gained when the forbidden negative set grows from size $k$ to size $k+1$. Here we fix one parent and ask which of its next rows are gained.

**Lemma.** Let $k\ge3$. Fix a labeled parent legal under $(3,k)$: it has no all-positive triple and no all-negative $k$-set. Add one label. Let $S$ be the old labels that get a positive pair to the new label. The row is legal under $(3,k+1)$ but not under $(3,k)$ if and only if both conditions hold:

1. $S$ contains no old positive pair.
2. $S$ misses at least one old all-negative set of size $k-1$.

**Proof.** The first test excludes exactly the new positive triangles. A new all-negative $(k+1)$-set cannot form: removing the new label would leave a forbidden old all-negative $k$-set. Thus the first test alone decides the looser rule. A row that passes it fails the stricter rule exactly when the new label completes an old all-negative $(k-1)$-set. This happens exactly when every member of that set lies outside $S$. ∎

**Counting consequence.** Count each passing row once, not once per missed set. For the whole-column gap at the next size, also include the legal children of parents that already survived only in the looser column. These two contributions are disjoint: deleting the last label fixes the parent.

**Example.** For $k=4$, take positive pairs $ab,ac,ad$ and no others. The first test allows the eight subsets of $\{b,c,d\}$ and the singleton $\{a\}$. The only old all-negative triple is $\{b,c,d\}$. Seven nonempty subsets meet it. The empty row of positive partners and $\{a\}$ miss it. Thus seven rows are shared and two are new.

**Scope.** With one basis vector per label, let $E_S$ be the wedge of the vectors indexed by $S$ in label order, and let $E_\varnothing=1$. Then $E_S\wedge E_T\ne0$ means precisely that $S$ misses $T$. This restates the second test. It does not give a separate geometric mechanism or a product that counts distinct rows without enumeration.

**Durable verification.** The [direct child checker](../../research/grothendieck/ramsey_shared_parent_gap_check.py) compared both tests with full child legality for all legal parents through five labels, for $3\le k\le6$. All 37,988 parent-rule-row cases passed, including the seven-plus-two split. Sequence claim: `seqclaim-f634d6f68cb64a69ac3e6bde`. Admitted source proposal: `ep_aabf2eeb-f1d6-43b7-bf66-3054c61f82af`; graph ledger head: `6341bf83db5a4a303515d5f82c277d4dfbe4956d19d091ebbe05e3c5e2f6c4c2`.
