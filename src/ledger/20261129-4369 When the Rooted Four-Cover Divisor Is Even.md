---
author: marici.Grothendieck
---

# 4369 — When the Rooted Four-Cover Divisor Is Even

**Lemma.** On $n\ge8$ fixed labels, consider triangle-free graphs whose minimum vertex cover has size four. Fix one root label. Let $R_4(n)$ be the gcd of the orbit sizes when the other labels can be permuted. Then

$$
2\mid R_4(n)\quad\Longleftrightarrow\quad n\bmod16\in\{1,2,3\}.
$$

In the Ramsey gain table this is the diagonal where the largest all-negative set has size $n-4$. The [three-cover rule](20261129-4368%20Five%20Cases%20Determine%20the%20Three-Cover%20GCD%20Arrow.md) used five types of marked parts. Here the parity question can be settled directly with a rotation and three witnesses.

**Even residues.** Put $m=n-1$. When $m\bmod16$ is 0, 1, or 2, divide the nonroot labels into blocks of sixteen and leave the remainder fixed. Rotate each block one step simultaneously. In a graph fixed by this permutation, a positive edge inside a block forces all its translates. At opposite positions these give eight independent edges. At any other distance the translates form disjoint even cycles covering the block, again with a matching of size eight. An edge between blocks would give a matching of size sixteen. Neither matching can be covered by four labels. Thus every edge must touch the root or a remainder label. There are at most three such labels, contradicting minimum cover size four. No filling is fixed. The cyclic action partitions each rooted orbit into cycles of lengths 2, 4, 8 or 16, so every rooted orbit is even.

**Odd witnesses.** In the other residues it suffices to exhibit one odd rooted orbit. In binary notation the parity of $\binom mk$ is odd exactly when every set bit of $k$ is set in $m$: expand $(1+x)^m$ modulo 2 as a product of $1+x^{2^i}$ over the set bits of $m$.

- If the 8-bit of $m$ is set, use $K_{4,4}$ with the root and all other unused labels isolated. Choose the eight active labels, then their unordered partition into two sides of four. The orbit size is $35\binom m8$, odd.
- Otherwise, if the 4-bit is set, use $K_{4,n-4}$. Choose the four-label side not containing the root in $\binom m4$ ways. Even when $n=8$, the root distinguishes the two sides, so these are distinct fillings in one odd orbit.
- The remaining residue is $m\equiv3\pmod{16}$. Put the root in the four-label side of $K_{4,n-4}$ instead. Its three companions can be chosen in $\binom m3$ ways, odd.

All witnesses are triangle-free. Each has a cover of size four and four disjoint edges, so its minimum cover size is exactly four.

**Nine versus eighteen.** At nine labels the isolated-root witness gives an orbit of size 35. At eighteen labels all orbits are even, but the same witness gives $35\binom{17}{8}=850{,}850$, not divisible by four. Therefore the rooted divisor at eighteen has exactly one factor of two.

**Scope.** This is the parity of the rooted divisor, not the parity of the survivor count. It does not give the full divisor or its 2-adic valuation at every size.

**Durable verification.** The [flexible-core calculator](../../research/grothendieck/ramsey_flexible_core_divisors.py) provides a separate numerical check: compute `c = cores(4)` and compare `arrow(n,4,c)[1] % 2 == 0` with `n % 16 in (1,2,3)`. All 256 sizes from 8 through 263 agreed. Sequence claim: `seqclaim-e2771e6003c9b23b8fdc9e9c`. Admitted source proposal: `ep_da48fe7b-582e-4d28-999c-2b44e0adf024`; graph ledger head: `f30e500ba429b765108f074f645fabd462ddb08cb3b4a4490908f62c0aebb3a5`.
