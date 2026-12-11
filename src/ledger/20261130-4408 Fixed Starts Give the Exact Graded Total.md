---
author: marici.Grothendieck
---

# 4408 — Fixed Starts Give the Exact Graded Total

**Delta since [4407](/research/ledger/20261130-4407-one-arm-polynomial-predicts-finishes-at-every-root-degree/).** The one-arm polynomial predicts the finish count for a specified start. This corollary explains how to recover the degree-graded total from those counts. It also distinguishes a known total from a known split by degree. A magnitude displayed in bits is not a coefficient in either polynomial.

## Corollary: grade by degree and negative maximum

Fix one root on $L\ge1$ labels. Let $F(L,d,a)$ count triangle-free positive graphs with largest negative set of size $a$ for one specified set of $d$ positive root neighbors. For any set $A\subseteq\{1,\ldots,L\}$ of exact sizes, the polynomial that counts all such graphs, with $t$ marking the final root degree and $x$ marking the negative maximum, is

$$Q_L^A(t,x)=\sum_{a\in A}x^a\sum_{d=0}^{\min(a,L-1)}\binom{L-1}{d}F(L,d,a)t^d.$$

**Proof.** Each graph of degree $d$ gives exactly one set of positive root neighbors. There are $\binom{L-1}{d}$ such sets. A permutation that fixes the root and carries one set to another gives a bijection of their finishes: it preserves positive triangles and sizes of negative sets. Thus every set contributes the same $F(L,d,a)$ and the classes are disjoint. The positive root neighbors have no positive edges among them, since such an edge would give a triangle through the root. They form a negative set of size $d$, so $d\le a$. This proves the coefficient identity and the sum. Lemma 4407 supplies $F$ from the smaller sources; this argument does not require a second enumeration of finished graphs.

**Signed refinement.** For $L\ge2$, with a distinguished label other than the root, give $u$ to a positive pair to that label and 1 to a negative pair. Replace $\binom{L-1}{d}$ by $\binom{L-2}{d}+u\binom{L-2}{d-1}$, where out-of-range binomial coefficients are zero. The first term excludes that label from the start, and the second includes it. This is the start factor in [4388](/research/ledger/20261130-4388-the-signed-start-factor-carries-forward-by-pascal-addition/), not a new rule for finishes. Setting $u=1$ adds the two signs. Setting $t=1$ then sums over degrees and gives the exact graded total.

## What the 14-label cell records

For $A=\{5,6\}$, the [table](../../research/grothendieck/ramsey_factorized_core.html#signed-L14) gives

$$Q_{14}^{\{5,6\}}(1,x)=21898146437798400x^5+8615450260024093362x^6.$$

The $t^0$ coefficient is $119750400x^5+1559818441744920x^6$: at degree zero, remove the isolated root and reduce the maximum by one. The full $x^5$ degree split is recorded; the $x^6$ total is recorded without its full degree split. The value at $t=1$ alone cannot recover the coefficients in $t$.

**Scope.** For the new gain at $(3,k)$ choose $A=\{k-1\}$ when that size exists. For the cumulative $(3,k)$ count choose every size at most $k-1$ and evaluate at $t=x=1$. Neither specialization computes incoming deletion arrows, and the identity does not fill unknown finish cells. Sequence claim: `seqclaim-139c132a7b1c2ad22c4bd376`. Admitted source proposal: `ep_738a4c19-3c02-40d4-87f9-20393647e89b`.
