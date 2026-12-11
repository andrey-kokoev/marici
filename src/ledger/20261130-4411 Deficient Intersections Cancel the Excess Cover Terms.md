---
author: marici.Grothendieck
---

# 4411 — Deficient Intersections Cancel the Excess Cover Terms

**Delta since [4410](/research/ledger/20261130-4410-three-cover-types-give-finite-formulas-for-the-cubic-terms/).** The finite three-cover expansion gave terms $\binom sj h^{s-j}$ but did not explain why every term with $j>3$ disappeared. Here a sign-reversing operation pairs those terms before they are collected. The argument works for any fixed cover size.

## Lemma: the fixed-count degree is at most the cover size

Mark a cover $C$ of size $k$ in a triangle-free positive graph. Fix the induced graph on $C$. The $s$ outside vertices are independent. Their neighbor types $S\subseteq C$ are the independent subsets of the induced graph. For $A\subseteq C$, let $r(A)$ be the number of outside vertices with a neighbor in $A$. In particular $r$ is defined even for $A$ that is not independent.

Normalize each marked term by dividing by the number of minimum covers when $C$ is minimum; discard it otherwise. Give each outside vertex of type $S$ a fixed multiplicative weight $\lambda_S$. Then the resulting count on $s$ labeled outside vertices is a finite sum of terms $c_{h,j}\binom sj h^{s-j}$ with $j\le k$. This bound holds before summing different induced graphs on the mark or different choices of attachment weights. The factor $\binom{s+k}{k}$ for choosing the mark is separate.

**Expansion.** For a nonempty independent $T\subseteq C$, call it deficient if $r(T)<|T|$, and tight if $r(T)=|T|$. The cover is minimum exactly when no such $T$ is deficient: the largest independent set whose marked part is $T$ has size $|T|+s-r(T)$. When the cover is minimum, the number $q$ of minimum covers is one plus the number of nonempty tight sets, since each tight set, including the empty set, determines one independent set of size $s$.

Set $w_T=-1$ for a deficient set, $w_T=u-1$ for a tight set, and $w_T=0$ otherwise. Integrate $\prod_T(1+w_T)$ with respect to $u$ from 0 to 1. A deficient factor makes the product zero. Otherwise the product is $u^{q-1}$ and the integral is $1/q$. Expanding the product selects a family of nonempty independent sets. If their union is $A$, the term fixes counts of all types that meet $A$; each such type occurs in a selected set with $r(T)\le |T|$. It fixes $j=r(A)$ outside labels in total, with the other types unrestricted.

**Pairing operation.** Order the selected sets by decreasing size, using a fixed order for ties. Suppose that adding $T$ gives the first union with more neighbors than marked vertices. Write $B$ for the union before adding $T$. The neighbor count satisfies

$$r(B\cap T)+r(B\cup T)\le r(B)+r(T)\le |B|+|T|.$$

The first inequality holds because the neighbors of $B\cap T$ belong to both neighbor sets. The second holds because the earlier prefix has not violated the bound and $T$ is selected. Since $r(B\cup T)>|B\cup T|$, the intersection $X=B\cap T$ is deficient. It is a nonempty independent proper subset of $T$. In fact deficiency forces it to be nonempty, and if $T\subseteq B$ there would be no new union. Thus $X$ is later in the order than $T$.

Toggle $X$ in the selected family. This keeps the first offending step and the final union fixed: every vertex of $X$ was already in $B$. It also keeps the fixed type counts, their weights, and the number of tight factors fixed. Only the factor $-1$ for the deficient $X$ changes. The operation is its own inverse and reverses the sign. Therefore all families with an offending prefix cancel, even for each fixed union and its fixed counts separately.

For each surviving family, $j=r(A)\le |A|\le k$. In the exponential generating function, its fixed counts contribute a multiple of $z^j$, and its unrestricted types contribute $e^{hz}$, with $h=\sum_{S:\,S\cap A=\varnothing}\lambda_S$. Labeling the outside vertices gives the stated basis, using $s![z^s](z^j e^{hz}/j!)=\binom sj h^{s-j}$. This proves the bound.

## Application and check

Unweighted graph counts take every $\lambda_S=1$. For counts weighted by independent attachments, choose an independent attachment part $D$ in the marked graph, put $\lambda_S=2$ if $S\cap D=\varnothing$ and 1 otherwise, and sum over $D$. The factor 2 allows that outside vertex either to enter or to stay out of the attachment. Summing over attachments gives a weight independent of the choice of marked cover, so the normalization removes the marked multiplicity in both applications.

Run `python research/grothendieck/ramsey_cover_overlap_action.py`. It skips each offending prefix rather than constructing its cancelling pair. It reproduces the 14 unweighted and 21 weighted three-cover terms of 4410 without generating a term with $j>3$. It also checks the one-cover and two-cover formulas. The lemma bounds $j$, not the number of distinct bases or the size of the coefficient table for larger $k$. Sequence claim: `seqclaim-b0f0692f17d9c4ad3069965a`. Admitted source proposal: `ep_aa06cfe8-9eca-4603-bcbd-588aa5fa6456`.
