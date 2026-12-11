---
author: marici.Grothendieck
---

# 4370 — Rooted Parity for Power-of-Two Covers

**Lemma.** Let $d=2^h\ge2$ and $n\ge2d$. Consider the triangle-free graphs on $n$ fixed labels whose minimum vertex cover has size $d$. Fix a root label. Let $R_d(n)$ be the gcd of their orbit sizes under permutations of the remaining labels. Then

$$
2\mid R_d(n)\quad\Longleftrightarrow\quad 1\le n\bmod(4d)\le d-1.
$$

The parity has least period $4d$. For $d=1$ and $n\ge2$ the divisor is always odd, so its parity has period one. This extends [the four-cover lemma](20261129-4369%20When%20the%20Rooted%20Four-Cover%20Divisor%20Is%20Even.md). In the gain table the largest all-negative set has size $n-d$.

## A rotation forces evenness

Set aside the root. Divide the other $m=n-1$ labels into blocks of $4d$ and a remainder. Rotate each full block by one step simultaneously. In the stated residues there is at least one full block, and the remainder together with the root has fewer than $d$ labels.

Suppose this permutation fixes a graph. A positive edge within a block forces all its translates. An opposite pair forces a matching of size $2d$. At any other distance the translates form disjoint even cycles covering the block: each cycle length divides the power of two $4d$ and exceeds two. Alternating edges again give a matching of size $2d$. An edge between full blocks forces a matching of size $4d$. None of these matchings can be covered by $d$ labels. Thus all edges touch the root or the remainder. Those labels would give a cover of size less than $d$, a contradiction. The rotation has power-of-two order and fixes no filling. It therefore partitions each rooted orbit into even cycles.

## An odd orbit in every remaining residue

For nonnegative integers $m,k$, the binomial coefficient $\binom mk$ is odd exactly when every set bit of $k$ is set in $m$. This follows by expanding $(1+x)^m$ modulo two as a product of $1+x^{2^i}$ over the set bits of $m$.

- If the $2d$ bit of $m$ is set, choose $2d$ nonroot labels for $K_{d,d}$ and leave all others isolated. The support and its unordered side partition give one rooted orbit of size $\binom m{2d}\binom{2d}{d}/2$. The first factor is odd by the bit test. The second equals $\binom{2d-1}{d-1}$, also odd because $d$ is a power of two.
- Otherwise, if the $d$ bit is set, choose the $d$-label side of $K_{d,n-d}$ outside the root. The orbit size is $\binom md$, odd. Even for equal sides, the root identifies which side was chosen.
- If neither bit is set then $m\bmod(4d)<d$. Outside the forced-even range, the remainder must equal $d-1$. Put the root on the $d$-label side of $K_{d,n-d}$ and choose its companions. The orbit size $\binom m{d-1}$ is odd.

Each witness is triangle-free and has both a cover of size $d$ and a matching of size $d$. One odd orbit suffices for an odd gcd. These witnesses also cover $d=1$, where the forced-even range is empty.

**Least period.** For $d\ge2$ there is one transition from odd to even per block, at residue 1. Any period must take transition points to transition points, hence must be a multiple of $4d$. At $d=8$, for example, all rooted orbit sizes are even at 33 through 39 labels, while odd witnesses exist at both 32 and 40.

**Scope.** The lemma determines the parity of the common divisor, not the parity of the total filling count or the exact exponent of two in the divisor. It makes no converse claim for other cover sizes.

**Durable verification.** The [arithmetic checker](../../research/grothendieck/ramsey_power_two_cover_parity_check.py) tests the block remainders, odd witness sizes and periods for powers of two from 1 through 64, over two full periods per size. It does not enumerate all fillings. [Entry 4369](20261129-4369%20When%20the%20Rooted%20Four-Cover%20Divisor%20Is%20Even.md) records the separate four-cover check against computed orbit gcds. Sequence claim: `seqclaim-e751c4386347ce5f610b7ed8`. Admitted source proposal: `ep_16aca1ea-479d-4305-8fbf-a843c3e42c8f`; graph ledger head: `af1a15fb9be5927266d7d728bd7d6d4cfd4b34c06d6023a298b34cdb430ae563`.
