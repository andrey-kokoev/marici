---
author: marici.Grothendieck
---

# 4367 — A Closed Formula on the Two-Cover Diagonal

**Definition.** Draw one edge per positive pair. Let $D(n,a)$ count the labeled triangle-free graphs on $n$ labels with independence number $a$. Fix one root label. Let $d(n,a)$ be the gcd of the orbit sizes under permutations of the other labels. On a nonempty cell put $F(n,a)=D(n,a)/d(n,a)$. This is a normalized count, not the number of orbits.

**Theorem.** For $n\ge4$ and $q=n-2$,

$$
F(n,n-2)=\frac{\gcd(n-1,4)}{n-1}\binom n2
\left[4^q+3^q-(3q+8)2^{q-1}+2q+2\right].
$$

The binomial coefficient times the bracket is the labeled count. The prefactor is the reciprocal of the rooted symmetry divisor. Both have separate counting proofs.

## Count the fillings

By [entry 4364](20261129-4364%20An%20Adjacent%20Ramsey%20Column%20Gap%20Counts%20a%20Minimum%20Cover%20Size.md), the minimum vertex cover has size two. Choose an unordered pair of centers in $\binom n2$ ways. Vertices with no edges may remain isolated. The nonisolated part has three possible forms:

1. **Connected, with a bipartition side of size two.** Take that side as the centers. Each other vertex meets neither, the first, the second, or both. At least one must meet both for connectivity. At least two must be active, since a star has cover size one. This gives $4^q-3^q-q$ assignments per pair. If both sides have size two the graph was counted twice. Subtract $15\binom n4$ from the total: each four-label support admits 12 paths and three squares.
2. **Two adjacent centers, each with at least two leaves.** Each other vertex attaches to neither center or to one of them, never both. Exclude assignments where either center gets zero or one leaf. Inclusion–exclusion gives $3^q-(q+2)2^q+q^2+q+1$ per pair. The centers are unique. If either had only one leaf, the graph would already be in case 1.
3. **Two separate stars, each with at least one edge.** Start with $3^q-2\cdot2^q+1$ assignments per pair (neither, first star, second star; neither star is empty). For each star with just one leaf give the assignment half weight, since either endpoint can be its center. Expanding those two half-weight corrections subtracts $q(2^{q-1}-1)$ and adds $q(q-1)/4$ per pair.

These cases exhaust the possibilities: two nonadjacent covering vertices in one connected component form one side of its bipartition; two adjacent covering vertices cannot share a neighbor. In separate components each must cover a whole star. Adding the three counts with their corrections gives the bracket above times $\binom n2$.

## Find the exact divisor

Put $m=n-1$. Rotate the $m$ nonroot labels in a fixed circle. No legal graph is fixed by a rotation of odd prime order $p$. Its nonroot cycles all have length $p$. An edge between two cycles forces a matching of size $p$. Within one cycle an edge forces a triangle for $p=3$, or a cycle of length at least five for larger $p$. None permits a triangle-free graph of cover size two. If there is no nonroot edge, the root covers the graph by itself. An order-eight rotation is also impossible: between two cycles one edge forces a matching of eight; within a cycle its translates contain a matching of four (opposite pairs or disjoint even cycles).

Thus the stabilizer under rotations has order dividing $\gcd(m,4)$. Every rotation orbit, hence every full rooted orbit, has size divisible by $m/\gcd(m,4)$.

For sharpness when $n\ge5$, three rooted families have sizes $m$, $\binom m2$, and $3\binom m4$: use $K_{2,n-2}$ with the root on the small side or the large side, or use two disjoint edges with the root isolated. Each is one rooted orbit. Their gcd is $m/\gcd(m,4)$: the first size is already sharp for odd $m$; the second removes a factor of two when $m$ is twice an odd number; when four divides $m$, the third has exactly two fewer factors of two than $m$. At $n=4$, the three labeled squares form an orbit of size three and meet the lower bound. This proves the divisor and the formula.

**Scope.** This result is for minimum cover size two. It gives $F(7,5)=6{,}377$, not $F(7,3)=769$; that cell has cover size four.

**Durable verification.** The [independent orbit checker](../../research/grothendieck/ramsey_two_cover_formula_check.py) checks both parts by generating triangle-free graphs and computing root stabilizers. At $n=4,5,6,7,8$ it gives labeled counts $18,310,2805,19131,112196$ and divisors $3,1,5,3,7$. Sequence claim: `seqclaim-5570173d38b1c411744b037a`. Admitted source proposal: `ep_180fd020-03b4-4492-bb17-01e7c89edbb7`; graph ledger head: `08bf38767c241d82bb7eac56839a11e5d4ba193f6e1ef01d321fb0802e572b19`.
