---
author: marici.Grothendieck
---

# 4410 — Three Cover Types Give Finite Formulas for the Cubic Terms

**Delta since [4401](/research/ledger/20261130-4401-two-cover-vertices-give-the-third-saturated-rejection-count/) and [4409](/research/ledger/20261130-4409-two-outside-vertices-give-the-full-finish-polynomial/).** Entry 4401 removed the multiplicity of a marked minimum cover of size two. Entry 4409 held the outside size fixed. Here the **cover size** is fixed at three and the label count varies. A finite check on neighbor types gives both the unweighted count and the count weighted by independent attachments. No source catalogue is needed to evaluate either formula.

## Marked three-cover lemma

Let $N_3(n)$ count labeled triangle-free positive graphs with minimum cover size three, and let $W_3(n)$ sum their numbers of independent sets, including the empty set. Both counts are zero for $n<3$. For $n\ge3$, choose a marked three-vertex cover with its labels in order. The positive graph $H$ on the cover is empty, a single edge, or a path, with respectively one, three, or three assignments to those labels. The other $s=n-3$ vertices are independent. Each has a neighbor type $S$, an independent subset of $H$.

Let $c_S$ be the multiplicity of type $S$. For each independent $T$ in $H$, put $r_T=\sum_{S:\,S\cap T\ne\varnothing}c_S$. A largest independent set whose intersection with the mark is $T$ has size $|T|+s-r_T$. Thus the mark is minimum if and only if every $r_T\ge |T|$. In this case the number $q$ of minimum covers is the number of equalities: at equality take $T$ and every outside vertex not joined to it. The empty $T$ always gives one equality. Divide the marked weight by $q$ to count each graph once. The count of independent attachments on the resulting graph is $\sum_T 2^{s-r_T}$, since each allowed outside vertex can be taken or left out.

## Replace the type multiplicities by a finite expansion

For the test and the divisor $q$, a type count of four or more is indistinguishable from four: every threshold $|T|$ is at most three. Keep only the status $0,1,2,3,\ge4$ of each nonempty type. The empty neighbor type has no effect on the test and is unrestricted.

For a given status, a type with count $c\le3$ contributes $(\lambda z)^c/c!$. A type with count at least four contributes $e^{\lambda z}-\sum_{i=0}^3(\lambda z)^i/i!$. The unrestricted type contributes $e^{\lambda z}$. For $N_3$, set all $\lambda=1$. For the $T$ term in $W_3$, set $\lambda=2$ on types disjoint from $T$ and 1 elsewhere. Then the product of the type weights contains $2^{s-r_T}$. Multiply by $s!$ after coefficient extraction to assign labels to the types, by $\binom n3$ to choose the mark, and divide by $q$. Sum over valid statuses, the three shapes with their multiplicities, and, for $W_3$, the independent choices of $T$.

Expanding these finite products gives the following exact coefficients. In each entry, the list is indexed by $j=0,1,\ldots$. Multiply coefficient $j$ by $\binom sj h^{s-j}$, sum the column, and multiply by $\binom n3$. Omit terms with $j>s$. This basis follows from $s![z^s](z^j e^{hz}/j!)=\binom sj h^{s-j}$.

| $h$ | $N_3$ | $W_3$ |
|---:|---|---|
| 1 | $-7,-10,31/5,-31/2$ | — |
| 2 | $21,33,3$ | $-41,-189/2,281/5,-519/2$ |
| 3 | $-9,-21/2$ | $48,114,21$ |
| 4 | $-12,-27/2$ | $75,183,48$ |
| 5 | $3$ | $-45,-153/2$ |
| 6 | $3$ | $-54,-189/2$ |
| 7 | — | $3$ |
| 8 | $1$ | $-12,-81/2$ |
| 9 | — | $7$ |
| 10 | — | $12$ |
| 12 | — | $6$ |
| 16 | — | $1$ |

The columns have 14 and 21 nonzero coefficients. After division by $\binom n3$, their sequences satisfy constant-coefficient recurrences of orders 14 and 21: a base $h$ with last index $j$ contributes the factor $(E-h)^{j+1}$, with $E$ the forward shift. This follows because each base contributes $h^s$ times a polynomial in $s$ of degree $j$.

## Use in the shared degree-zero and degree-one pieces

With $m=L-2$, use the same source and attachment at $d=0$ and $d=1$. In $U_L$ the attachment leaves a maximum set untouched, so making the root pair positive raises the cover size by one. In $M_L$ the attachment meets every maximum set, so the cover size is unchanged. Thus the two cells are $U_L+yM_L$ and $y(U_L+M_L)$, where $y$ grades the cover size rather than the negative maximum. The cubic substitutions are

$$[y^3]U_L=N_3(m+1)-[y^2]M_L,\qquad [y^3]M_L=W_3(m)-[y^3]U_L.$$

For example, the formulas give $(132,0)$ at $L=7$ and $(16150680,93678340)$ at $L=10$. At $n=5$ they give $N_3=12$ and $W_3=132$: the 12 labeled five-cycles each have 11 independent sets.

**Verification and scope.** Run `python research/grothendieck/ramsey_low_cover_cubic_powers.py` to derive the coefficients from the finite statuses and check the two formulas against the direct marked sum for $n=3$ through $15$. `ramsey_low_cover_cubic.py` evaluates the shared cubic pieces. The finite expansion proves the formulas for every $n$; the check is not interpolation. The expansion shows that no term with $j>3$ survives. A short structural reason for that cancellation is not yet recorded. Sequence claim: `seqclaim-27dcc7ca257cec0a73ca1e47`. Admitted source proposal: `ep_110ae7da-99f5-4f43-9fa0-71f5376fe76e`.
