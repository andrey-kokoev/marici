---
author: marici.Grothendieck
---

# 4400 — Complement Stars Give the Second Saturated Rejection Count

**Delta since [4399](/research/ledger/20261130-4399-a-saturated-root-rejects-exactly-the-disjoint-maximum-sets/).** Fix the saturated neighborhood $S$ of size $a$. Among candidate parents with maximum negative set size $a$ and $S$ independent, reject one if it has a maximum set disjoint from $S$. On $2a$ parent labels the only possible partner is the complement. On $2a+1$ parent labels, two partners can reject the same candidate. Nevertheless we can count rejected candidates without a parent catalogue and without inclusion–exclusion over the partners.

## Complement-star lemma

The child has $L=2a+2$ labels. In its parent, $B=V\setminus S$ has $a+1$ labels. Rejection requires an independent $a$-set in $B$, so deleting a single vertex of $B$ removes every positive edge of $B$. The graph on $B$ cannot be empty: then the parent maximum would exceed $a$. Thus it consists of a star with $k\ge1$ leaves and $a-k$ isolated vertices. With one edge either endpoint can be deleted: the candidate has **two** disjoint partners of $S$. With at least two edges only the center can be deleted. Count the labeled graph on $B$ once in both cases.

Let $c$ be the center, $D$ the leaves, and $I$ the isolated vertices. For a fixed star, a cross-edge board between $S$ and $B$ gives a rejected candidate **if and only if**:

1. No row meets both $c$ and any leaf (no positive triangle).
2. The columns $I\cup D$ admit a matching into $S$.
3. The columns $I\cup\{c\}$ also admit a matching into $S$. The two matchings need not agree on $I$.

**Proof.** For an independent $X\subseteq B$, the largest negative set with precisely this part in $B$ has size $|X|+a-|N_S(X)|$. It is at most $a$ exactly when Hall's inequality holds for $X$. Every independent subset of $B$ lies in $I\cup D$ or $I\cup\{c\}$. Hall's theorem gives the two matching tests. The maximum is at least $a$ since $S$ is independent. The disjoint partner $I\cup D$ witnesses rejection. For a single-edge star fix either endpoint by label as center: interchanging the endpoints only exchanges the two tests.

## Prediction at twelve labels

The checker processes labeled columns on five fixed rows. For the shared columns $I$, keep the family of row sets reachable by a matching, not the number of matchings. For a center using $r$ rows there are $\binom ar$ choices. Test if the shared columns can extend to the center; retain the original shared state, then extend it through all the leaf columns on the other $a-r$ rows. Distinct cross-edge boards are counted once. No label factorial or split divisor is needed because $S$ is fixed.

| Leaves $k$ | Labeled stars on six vertices | Boards per star | Rejected parents |
|---:|---:|---:|---:|
| 1 | 15 | 101668020 | 1525020300 |
| 2 | 60 | 29989375 | 1799362500 |
| 3 | 60 | 9891925 | 593515500 |
| 4 | 30 | 2836725 | 85101750 |
| 5 | 6 | 0 | 0 |
| **Total** | | | **4003000050** |

The first row is exactly the excess one would count by listing witnesses instead of candidates. Subtracting the rejection total from the independently counted 11170358130 candidates gives **7167358080** finishes per fixed start. The same board calculation gives 2124 rejections for $a=3$ and 1721560 for $a=4$.

## Two terminal star sizes

If $k=a$, the leaves must match all $a$ rows while avoiding the nonempty center neighborhood. This is impossible. If $k=a-1$ and $a\ge2$, there is one isolate. The center must use precisely one row, and the isolate must join it so the leaves can match the other rows. The isolate must also join at least one other row, to match alongside the center in the second test. Therefore the number of boards per star is

$$a(2^{a-1}-1)M_{a-1}(1),$$

where $M_{a-1}(1)$ is the fixed-split perfect-matching count from [4394](/research/ledger/20261130-4394-a-square-root-removes-repeated-bipartitions-by-edge-count/). In particular the four-leaf row above is $5\cdot15\cdot37823=2836725$ boards per star.

**Scope and verification.** The lemma predicts the rejection count, not the candidate count, at this label size. It uses no classification of the full parent graphs. Run `python research/grothendieck/ramsey_saturated_star_rejection.py`. The board calculation uses only $a$ as input; it then compares all three totals with `ramsey_saturated_degree.csv` and checks the two terminal star formulas. Sequence claim: `seqclaim-19469bfbb062bc64b6bcfa38`. Admitted source proposal: `ep_8a45532c-3f5d-4076-a029-a8f7d3c51634`.
