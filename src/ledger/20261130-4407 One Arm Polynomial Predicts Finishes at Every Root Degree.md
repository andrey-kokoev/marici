---
author: marici.Grothendieck
---

# 4407 — One Arm Polynomial Predicts Finishes at Every Root Degree

**Delta since [4406](/research/ledger/20261130-4406-finish-counts-now-come-from-residual-sets-and-arm-supports/).** The residual test gives the maximum for chosen attachments. The saturated rule counts attachments when $d=a$. This lemma instead derives the full finish polynomial for any fixed start from one polynomial on the smaller source. In particular the new $x^6$ census in the combined table is a check, not an input to the formula.

## Lemma: extract a finish from one-arm coefficients

Fix a root on $L$ labels and its $d$ positive neighbors, the arms, with $0\le d<L$. Let $B$ be the triangle-free positive graph on the other $m=L-1-d$ vertices. Write $\mathcal I(B)$ for its independent sets, including the empty set. An independent set is an all-negative set in the signed graph. Define

$$P_B(\mathbf t)=\sum_{A\in\mathcal I(B)}\prod_{\substack{\varnothing\ne X\in\mathcal I(B)\\A\cap X\ne\varnothing}}t_X.$$

For an integer bound $k$, set $C_B(d,k)=0$ if $d>k$ or $1+\alpha(B)>k$. Otherwise set

$$C_B(d,k)=\sum_{\substack{\mathbf e:\ e_X\ge d+|X|-k\\\text{for every }\varnothing\ne X\in\mathcal I(B)}}[\mathbf t^{\mathbf e}]P_B(\mathbf t)^d.$$

The coefficient of $x^a$ in the finish polynomial per fixed start is

$$F(L,d,a)=\sum_{[B]}\frac{m!}{|\operatorname{Aut}(B)|}\bigl(C_B(d,a)-C_B(d,a-1)\bigr),$$

where $[B]$ ranges over the triangle-free source shapes on $m$ vertices. The formula counts finishes with largest negative set **exactly** $a$. No choice of arms enters the labeling factor.

**Proof.** The arms are pairwise negative: a positive edge between two arms would make a triangle with the root. The outside neighbors of each arm must be independent in $B$. These conditions and triangle-freeness of $B$ are sufficient, so each factor $P_B$ gives all choices for one labeled arm.

In the product, $e_X$ is the number of arms that attach to at least one vertex of $X$. A negative set without the root and with outside part $X$ can take exactly the other $d-e_X$ arms at most, and it can take all of them together. Its maximum size is therefore $|X|+d-e_X$. The empty $X$ gives $d\le k$. A negative set containing the root cannot use any arm and has maximum size $1+\alpha(B)$. These cases exhaust the negative sets, so $C_B(d,k)$ counts precisely the boards that pass bound $k$. Subtract the count for bound $a-1$ to keep maximum $a$. Each source shape has $m!/|\operatorname{Aut}(B)|$ labelings on the fixed outside labels. This proves the formula, including $d=0$, where the empty product has coefficient one and only the root bound remains.

## Evaluation and scope

For each $X$ keep only hits up to $\max(0,d+|X|-k)$. Multiplication in these capped coordinates is exact for the extraction: counts above a threshold never affect acceptance. The predictor groups one-arm rows that give the same hit vector. This uses source data only and does not generate finished graphs. With $d=k$, the inequalities reduce to the saturated Hall tests. At $d=0$, the coefficient is simply the labeled source count at maximum $a-1$.

[Predictor](../../research/grothendieck/ramsey_native_finish.py): run `python research/grothendieck/ramsey_native_finish.py L d a` with a complete triangle-free graph6 source catalogue on stdin (only shapes with $\alpha(B)\le a-1$ are needed). The `--audit-prefix` option takes a directory of the smaller `r36_N.g6` files. It checks the formula against direct attachment tests on three small sources and against every saved $x^6$ degree coefficient from 6 through 10 labels. For $(L,d,a)=(10,4,7)$, the five-vertex sources alone give **211026**; for $(10,7,7)$, the two-vertex sources give **18054**, in agreement with the two-vertex formula in [4403](/research/ledger/20261130-4403-fixed-outside-size-gives-one-formula-across-saturated-degrees/).

**Limit.** The identity holds for every degree but does not supply the outside shapes, or bound the number of capped coefficient states by a small function. The source-based replay does not yet include the displayed $x^6$ rows at 11 and 12 labels. Sequence claim: `seqclaim-64c50d8887cad8617424ba7a`. Admitted source proposal: `ep_520e1e0b-6e97-4caf-b18d-5e5ba7a0e599`.
