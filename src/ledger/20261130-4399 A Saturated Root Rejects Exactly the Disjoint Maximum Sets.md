---
author: marici.Grothendieck
---

# 4399 — A Saturated Root Rejects Exactly the Disjoint Maximum Sets

**Delta since [4398](/research/ledger/20261130-4398-when-a-near-maximum-changes-a-four-arm-finish/).** At degree four we had to test whether a near-maximum set, combined with three arms, could give a fifth or sixth negative vertex. At $d=a$ the arms themselves are already a negative $a$-set. This changes the counting problem: delete only the root and count maximum sets in the parent that have **no disjoint partner**. There is no need to enumerate ordered five-arm attachments. The first rejection count is a balanced matching count of the type in [4394](/research/ledger/20261130-4394-a-square-root-removes-repeated-bipartitions-by-edge-count/), now on a **fixed** split.

## Two forms of the saturated-root test

**Attachment form.** Fix $a$ independent arms $S$ and the graph $B$ on the other nonroot labels. Use triangle-safe attachments (each arm joins an independent subset of $B$). For an independent $X\subseteq B$, let $N_S(X)$ be the arms joined to at least one member of $X$. The filling has maximum negative size exactly $a$ if and only if

$$\alpha(B)\le a-1,\qquad |N_S(X)|\ge |X|\quad\text{for every independent }X\subseteq B.$$

Sets containing the root have maximum size $1+\alpha(B)$. A negative set not containing the root can use all of $X$ and exactly the arms outside $N_S(X)$, giving maximum $|X|+a-|N_S(X)|$ for that $X$. This proves the criterion. Covering every single vertex is necessary but not sufficient: two independent vertices attached only to the same arm can replace that arm and gain one vertex.

**Parent form.** Put $n=L-1$. In a triangle-free parent $H$ with $\alpha(H)=a$, write $\mathcal M(H)$ for its maximum independent sets. Join the new root positively to $S\in\mathcal M(H)$ and to nothing else. This is reversible. A negative set containing the root can gain a vertex exactly when some $T\in\mathcal M(H)$ is disjoint from $S$. A parent of smaller maximum cannot supply $S$; a larger maximum remains too large in the child. Thus, for a *specified* neighborhood, the count is

$$\operatorname{Finish}(L,a,a)=\frac{1}{\binom{n}{a}}\sum_{H}\frac{n!}{|\operatorname{Aut}(H)|}\,\#\{S\in\mathcal M(H):\; S\cap T\ne\varnothing\ \forall T\in\mathcal M(H)\},$$

where $H$ runs over unlabelled parent shapes with maximum $a$, and $n\ge a$. The binomial divides out the choice of the specified neighborhood by relabeling. Count each rejected $S$ only once, however many partners it has.

## First rejection: a fixed board, not a matching multiplicity

For $n<2a$ no two candidates can be disjoint. At $n=2a$ a disjoint partner must be the entire complement of $S$. A rejected parent therefore consists of two specified independent sides of size $a$. Its cross-edges have maximum independent set size exactly $a$ if and only if they contain a perfect matching (bipartite matching–cover theorem). Conversely each such board rejects the chosen $S$. **The first correction per fixed start is exactly $M_a(1)$**, the number of $a\times a$ zero-one boards admitting a perfect matching. Neither a split factor nor a factor for the number of matchings belongs here.

| $a$ | First $L$ | Candidates | Rejected | Finishes |
|---:|---:|---:|---:|---:|
| 3 | 7 | 508 | 247 | 261 |
| 4 | 9 | 143385 | 37823 | 105562 |
| 5 | 11 | 172913276 | 23191071 | 149722205 |

The board checker counts matrix rows one at a time. Its state is the family of column subsets reachable by a matching of the rows so far. Each next row determines one new state; this counts matrices once even when they have several matchings. It predicts all three rejection numbers without reading the parent shapes.

**Scope and verification.** The saturated-root criterion holds for any $a\ge1$. The full-column checker uses a smaller catalogue, not a closed formula for the parent shapes. At $L=17,a=5$ it gives $605236124908800-604996624108800=239500800000$; at $L=18$ every candidate is rejected. Compile `research/grothendieck/ramsey_saturated_degree.rs` with `rustc -O`; pass $n=L-1$ and the complete decompressed size-$n$ $R(3,6)$ graph6 catalogue on stdin. `ramsey_saturated_degree.csv` records all 48 comparisons for $L=3,\ldots,18$, $a=3,4,5$. The renderer checks these against the independently counted finish cells. Run `python research/grothendieck/ramsey_saturated_first_rejection.py` for the three fixed-board checks. Sequence claim: `seqclaim-9eaef9773bae94a41173ae72`. Admitted source proposal: `ep_1dcc0044-e8b7-4efb-9343-8f9617f28b67`.
