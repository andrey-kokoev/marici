---
author: marici.Grothendieck
---

# 4412 — A Marked Cover Gives Every Root Degree Coefficient

**Delta since [4407](/research/ledger/20261130-4407-one-arm-polynomial-predicts-finishes-at-every-root-degree/), [4408](/research/ledger/20261130-4408-fixed-starts-give-the-exact-graded-total/), and [4411](/research/ledger/20261130-4411-deficient-intersections-cancel-the-excess-cover-terms/).** The one-arm formula starts with a specified root degree and smaller outside graph. The marked-cover rule starts with a cover size and gives **all** root degrees at once. Division by the number of starts in 4408 then gives each fixed-start cell. The degree-zero and degree-one cells also share one explicit construction: change only the sign of one root pair.

## Lemma: from a marked cover to one fixed start

Let $C_k(L,d)$ count labeled triangle-free positive graphs with minimum cover size $k$, for one specified root and one specified set of its $d$ positive neighbors. Put $s=L-k$. Choose a marked cover of $k$ labels. Its positive graph $H$ is triangle-free. Outside it there are no positive edges, and the neighbor type $S$ of each outside vertex must be independent in $H$. Let $c_S$ count outside vertices of type $S$, with $\sum_S c_S=s$. Put $r(T)=\sum_{S:\,S\cap T\ne\varnothing}c_S$.

**Keep** a type assignment if each independent $T$ of $H$ satisfies $r(T)\ge|T|$. Let $q$ be the number of equalities, including $T=\varnothing$. Define the number of vertices of degree $d$ by

$$D_d=\sum_{v\in V(H)}[\deg_H(v)+r(\{v\})=d]+\sum_S c_S[|S|=d].$$

Then the same formula applies to every degree:

$$C_k(L,d)=\frac{\binom Lk}{L\binom{L-1}d}\sum_{H,\mathbf c\ \mathrm{kept}}
\binom{s}{(c_S)_S}\frac{D_d}{q}.$$

The sum uses labeled graphs $H$ on the marked labels. Equivalently, use their shapes with their labeling counts. The fixed-start polynomial is $P_{L,d}(y)=\sum_k C_k(L,d)y^k$. A term $y^k$ corresponds to $x^{L-k}$ in negative-maximum grading.

**Proof.** A negative set with marked part $T$ can take all $s-r(T)$ outside vertices that avoid $T$, but no others. The outside vertices alone attain size $s$. Thus the negative maximum is $s$ exactly when the tests pass. Each equality gives exactly one maximum set, whose complement is a minimum cover. This makes $q$ the number of times the graph is marked. The multinomial assigns labels to the outside types. With the factor $\binom Lk$, the sum counts each graph once per choice of a degree-$d$ root after division by $q$. There are $L\binom{L-1}d$ root-and-neighbor specifications. Relabeling gives a bijection between their classes, so division by this number gives the count per fixed start. This includes $k=0$: only the empty positive graph remains, and its degree is zero.

## Corollary: which terms shift between degrees zero and one?

For $L\ge2$, fix the root $r$ and a second label $v$. On the other $L-2$ labels choose a source $B$ and choose any independent attachment $A$ for $v$. Use the same $B,A$ in both columns. With $rv$ negative, the root is isolated and has degree zero. With $rv$ positive, its only positive neighbor is $v$. Changing this pair cannot create a triangle.

Weight each choice by $y^{\tau(B)}$, with $\tau(B)$ the minimum cover size. Let $U_L$ sum the choices in which $A$ leaves at least one maximum negative set of $B$ untouched. Let $M_L$ sum those in which $A$ meets all maximum sets. Then

$$P_{L,0}=U_L+yM_L,\qquad P_{L,1}=yU_L+yM_L.$$

**Proof.** Write $b=\alpha(B)$. With $rv$ positive, the root together with a largest negative set of $B$ gives $b+1$, and no negative set can use both $r$ and $v$. With $rv$ negative the maximum is $b+2$ exactly in the untouched case: both vertices can join an untouched $b$-set. Otherwise the maximum is $b+1$. Converting to cover size gives the two polynomials. In particular $P_{L,0}-P_{L,1}=(1-y)U_L$, and the sums of their coefficients are equal.

For an alternative evaluation, $C_k(L,0)=N_k(L-1)$ removes the isolated root. For $k\ge1$, $C_k(L,1)=W_{k-1}(L-2)$ counts the outside source with its independent attachment weight, as in 4410. These are specializations, not different definitions of the coefficient. For example, at $L=3$ the $d=1$ and $d=2$ cells each have only a one-cover term, but they are $2y$ and $y$ respectively.

**Verification and scope.** Run `python research/grothendieck/ramsey_root_cover_coefficients.py`. It uses only marked shapes and neighbor-type counts to check all 52 possible cells for $L=3$ through $10$, through cover size six, against the saved [cover table](../../research/grothendieck/ramsey_factorized_core.html#small-cover-table). The identity holds for general $L,d,k$; the executable check is bounded. It does not give a recurrence on the preceding totals alone. Sequence claim: `seqclaim-c00ca6da83fa21acd69de584`. Admitted source proposal: `ep_32af6759-9674-4c1d-8210-60a6d1466177`.
