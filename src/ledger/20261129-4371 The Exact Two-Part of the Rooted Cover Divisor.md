---
author: marici.Grothendieck
---

# 4371 — The Exact Two-Part of the Rooted Cover Divisor

**Lemma.** Let $d\ge2$ be a power of two and $n\ge2d$. Take triangle-free graphs on $n$ labels with minimum vertex cover $d$, fix one root, and let $R_d(n)$ be the gcd of the orbit sizes under permutations of the remaining labels. Write $P(x)$ for the largest power of two dividing a positive integer $x$. Put $m=n-1$ and $r=m\bmod(4d)$. Then

$$
P(R_d(n))=\begin{cases}
P(m-r)/(2d),&r<d-1,\\
1,&r\ge d-1.
\end{cases}
$$

[Entry 4370](20261129-4370%20Rooted%20Parity%20for%20Power-of-Two%20Covers.md) gives the second line by exhibiting an odd orbit. In the first line, $m-r$ is a positive multiple of $4d$, so the displayed quotient is an integer at least two.

**Common lower bound.** Let $L=P(m-r)$. Leave the root and the $r$ remainder labels fixed. Rotate the other labels synchronously in blocks of length $L$. The cyclic group of order $L$ has a unique subgroup of order $4d$. Its generator acts in cycles of length $4d$. It cannot fix a legal filling: an edge within such a cycle forces a matching of size $2d$, and an edge between cycles forces one of size $4d$. With neither type of edge, the root and remainder form a cover of size $1+r<d$. Thus no stabilizer contains this subgroup. Since subgroups of a cyclic two-group form a chain, each stabilizer has order at most $2d$. Every rotation orbit has size divisible by $L/(2d)$, hence so does every full rooted orbit.

**Matching upper bound.** On $2d$ nonroot labels place $K_{d,d}$ and leave the other labels isolated. Its minimum cover has size $d$ and its rooted orbit size is

$$
\binom m{2d}\,\binom{2d}{d}/2.
$$

The second factor is odd by the binary binomial test. The numerator product of the first factor has one term in each residue class modulo $2d$. Its multiple of $2d$ is $m-r$, since $0\le r<d-1$. Each other term has the same two-part as its least positive residue. These two-parts cancel those of $(2d-1)!$ in the denominator. The remaining two-part is $L/(2d)$. Thus one legal orbit attains the bound.

**Consequence.** For $n=1+4d\,2^j$, $j\ge0$, the two-part is $2^{j+1}$. Parity is periodic, but the exact exponent is unbounded for each fixed $d$. For example, at $d=4$ and $n=17,33,65$ the two-parts are 2, 4, 8.

**Scope and verification.** This concerns the gcd, not the two-part of the total count. Odd primes and other cover sizes are outside its scope. The [checker](../../research/grothendieck/ramsey_rooted_two_part_check.py) compares witness sizes for $d=2,4,8,16,32,64$ and $2d\le n<34d$. For $d=2,4$ it also compares the independently calculated [flexible-core gcds](../../research/grothendieck/ramsey_flexible_core_divisors.py). Sequence claim: `seqclaim-1fa90df7b825a59c63bde51c`. Admitted source proposal: `ep_39f68140-0b4f-44ed-b7b6-b27bd3808068`; graph ledger head: `d60468059eabfbdada533931c88a537fad5d5b5089e13db7e79016a36f85e22d`.
