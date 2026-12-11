---
author: marici.Grothendieck
---

# 4403 — Fixed Outside Size Gives One Formula Across Saturated Degrees

**Delta since [4402](/research/ledger/20261130-4402-tight-negative-sets-determine-the-next-saturated-arm/).** The tight-set recursion predicts a saturated cell by running through its $a$ arms. Now hold the outside size $m=L-1-a$ fixed and let $a=d$ vary. We can derive coefficients **without an arm count as input**, then evaluate them for any $a$. This predicts strips of cells, not just the previously tabulated powers.

## Fixed-outside lemma

Fix a labeled triangle-free graph $B$ on the $m$ outside vertices. An arm row is an independent subset of $B$, including the empty set. For the parent to have maximum negative size $a$, every nonempty independent $X\subseteq B$ must meet at least $|X|$ different rows: otherwise $X$ replaces fewer than $|X|$ arms. Conversely this condition bounds every negative set in the parent, and the arms themselves attain $a$. For the child keep only graphs with $\alpha(B)<a$, since the root joins a maximum set in $B$.

Write $E_{h,j}(a)=\binom aj h^{a-j}$ for $j\le a$, zero otherwise. The parent count on $B$ is a finite integer linear combination of these functions. To obtain it, take inclusion–exclusion over the failures of the row-hit inequalities. For a family $\mathcal C$ of failures put $U=\bigcup\mathcal C$ and $h=I(B-U)$, the number of independent subsets there. Let $p_{\mathcal C,j}$ count ordered lists of $j$ rows, each hitting $U$, in which every $X\in\mathcal C$ is hit at most $|X|-1$ times. Then the contribution is

$$(-1)^{|\mathcal C|}\sum_{j=0}^{\sum_{X\in\mathcal C}(|X|-1)}p_{\mathcal C,j}\,E_{h,j}(a).$$

**Proof.** Choose the $j$ arm positions that hit $U$ and fill them with one such list. Each other arm has $h$ choices. Every row hitting $U$ consumes at least one hit from the displayed bound on $j$. For the empty family this is simply $I(B)^a$. Sum over all failure families and then over labeled outside graphs. For $a>m$ all outside graphs pass the root test, so one expression gives the whole strip. For smaller $a$, retain the coefficients by outside maximum and omit $\alpha(B)\ge a$ for the child. No asymptotic assumption enters the identity.

## A formula small enough to read

For $m=2$ and $a\ge3$,

$$\operatorname{Finish}(a+3,a,a)=4^a+3^a-4\cdot2^a+2-a.$$

If the outside pair is positive, no row can take both vertices. The two must each be covered, giving $3^a-2\cdot2^a+1$. If the pair is negative, the two vertices can choose any nonempty sets of arms, except that they cannot both choose the same singleton. This gives $(2^a-1)^2-a$. The two cases are disjoint.

For $m=3$, write $E_{h,j}=E_{h,j}(a)$. Applying the lemma to the empty graph, three single-edge graphs, and three paths gives

$$8^a+3\cdot6^a+3\cdot5^a-12\cdot4^a-9\cdot3^a+21\cdot2^a-15E_{2,1}-7+14a-13\binom a2.$$

This gives **5885, 50401, 391620** for $a=4,5,6$. At $a=3$ it gives 508 *parents*. The empty outside triple fails the root test; its 247 parents are the matchable boards in [4399](/research/ledger/20261130-4399-a-saturated-root-rejects-exactly-the-disjoint-maximum-sets/). Removing them gives 261 finishes. The distinction between a parent count and a finish count matters at this boundary.

## The leading loss has a structural coefficient

For fixed $m\ge1$ and $a>m$, subtract the accepted count from the raw row count $\sum_B I(B)^a$. The term with the largest exponential base in this loss is exactly

$$m\,2^{m-1}\left(2^{m-1}\right)^a.$$

Every nonempty failure family has base at most $2^{m-|U|}$. To attain $2^{m-1}$, $U$ must be a singleton $\{v\}$ and $B-v$ must be edgeless. The sole failure is that no arm takes $v$; it consumes zero exceptional rows. Choose $v$ in $m$ ways and its positive neighbors in $2^{m-1}$ ways. All resulting outside graphs are triangle-free. All other loss terms have strictly smaller base. Thus the coefficient 12 at base 4 in the three-vertex loss is not fitted to the table: it is the count of these marked outside graphs.

**Scope and verification.** The formula needs the independent subsets of the outside graphs for the chosen $m$; it is not a short formula uniform in both $m$ and $a$. Run `python research/grothendieck/ramsey_fixed_outside_series.py`. It generates the coefficients for $m=1,2,3$, checks both the parent and finish predictions for $a=3,4,5$, and checks the leading-loss coefficient. The $m=3,a=6$ prediction is independently compared against direct matching tests on all labeled row assignments, not a fit to earlier rows. Sequence claim: `seqclaim-ff2d9c4332913f6b3f5b3671`. Admitted source proposal: `ep_6b8a9a86-adc1-4d36-8f7d-520ced2eee10`.
