---
author: marici.Grothendieck
---

# 4401 — Two Cover Vertices Give the Third Saturated Rejection Count

**Delta since [4400](/research/ledger/20261130-4400-complement-stars-give-the-second-saturated-rejection-count/).** Fix the independent positive neighborhood $S$ of a saturated root, $|S|=a$. At $L=2a+3$ the parent labels outside $S$ form a graph $B$ on $a+2$ vertices. A rejected parent has maximum independent set size $a$ and has a maximum independent set in $B$. Thus $\alpha(B)=a$, or equivalently its minimum vertex cover size is two. There can now be up to four disjoint partners **of $S$**, not necessarily disjoint from one another. We count parents rather than partner incidences. In contrast to the signed union correction in [4386](/research/ledger/20261130-4386-minimum-covers-give-the-overlap-corrections-for-a-diagonal-arrow/), all weights here are positive.

## Two-cover lemma

Mark a minimum cover $\{u,v\}$ of $B$, naming its endpoints in label order. The remaining $a$ vertices $R$ are independent. Record whether $uv$ is positive, and the four counts $(p,q,r,z)$ in $R$: joined only to $u$, only to $v$, to both, or to neither. If $uv$ is positive, $r=0$. These data specify the marked shape. Discard any shape with a cover smaller than two.

The number of distinct covers, hence of disjoint partners of $S$, is

$$h=1+[p+r=1]+[q+r=1]+[uv\text{ absent and }p+q+r=2].$$

**Proof.** Retain both marked vertices, replace exactly one, or replace both. Replacing $u$ requires covering its edges to $R$ with one vertex; their number is nonzero by minimality, so the replacement exists and is unique exactly at $p+r=1$. The same reasoning applies to $v$. Replacing both requires that $uv$ be absent and that two vertices cover all incident edges from $R$; fewer than two would contradict minimality. These alternatives are disjoint.

Let $D$ be the number of admissible cross-edge boards for this marked shape. Sum over the marked types with weight

$$\frac{1}{h}\binom{a+2}{2}\frac{a!}{p!q!r!z!}D.$$

Choosing the labeled cover and the four outside classes gives the numerator. Each rejected board has exactly $h$ choices of marked cover. Division removes that multiplicity even when different cover choices describe the same graph by different tuples.

## Which boards can pass?

Each row of the cross-edge board (the neighbors of one label of $S$) must be independent in $B$. To keep the parent maximum at $a$, each independent $X\subseteq B$ must have at least $|X|$ neighbors in $S$. For each independent subset $T\subseteq\{u,v\}$ it suffices to find a matching of the columns

$$T\ \cup\ (R\setminus N_B(T))$$

into $S$. Every independent $X$ is contained in one of these sets; conversely Hall's inequalities on its subsets are necessary. There are at most four matching tests. Their matchings need not agree.

**Existence shortcut.** Fix the two cover columns of the board. For each column in $R$, fill in every row allowed by triangle-freeness. This adds no triangle: $R$ is independent. Adding these edges cannot destroy a matching. Thus some board passes with the fixed cover columns if and only if this maximal board passes. Up to row permutations, only the four region sizes of the two cover columns matter. This tests existence without counting all boards.

For $a=5$, among the 54 ordered marked types of cover size two, the following finite test excluded exactly the zero-board types: $\max(p+r,q+r)=5$, or $r=4,z=1$, or $\{p,q\}=\{1,4\}$. In the first case a cover vertex joins all five independent outside vertices. A matching of those five into $S$ leaves no row that can join that cover vertex without a triangle. In the second case the two independent cover vertices are both confined to the same spare row. In the third case the cover vertex with four outside neighbors is confined to the row matched to the fifth outside vertex. Neither the other cover vertex nor any of those four neighbors can use that row, yet together they form an independent five-set. For the converse at $a=5$ the checker tests the maximal boards; the three-pattern list is not asserted for arbitrary $a$.

## Rejections per fixed start at thirteen labels

| Partners of $S$ | Labeled graphs $B$ | With at least one passing board | Rejected parents |
|---:|---:|---:|---:|
| 1 | 15036 | 13860 | 133788904200 |
| 2 | 3570 | 3255 | 139645248750 |
| 3 | 420 | 420 | 62650379400 |
| 4 | 105 | 105 | 32286452100 |

The four contributions sum to **368370984450**. Counting each partner instead of each parent would add **361805363850** duplicate incidences. Subtraction from the independently counted 600832635480 candidates gives **232461651030** finishes. The same construction predicts 3240 rejections at $(L,a)=(9,3)$ and 29876850 at $(11,4)$.

**Scope and replay.** The prediction needs neither a parent catalogue nor the candidate count as input. It predicts rejections, not the candidate count. Compile `research/grothendieck/ramsey_saturated_two_cover.rs` with `rustc -O`; pass the resulting executable path to `python research/grothendieck/ramsey_saturated_two_cover_check.py`. The Rust checker counts independent board rows, pruning a partial row subset if its size plus the residual independent maximum exceeds $a$. The Python checker tests existence via maximal boards and matchings, verifies the finite exclusion pattern, and compares the rejection totals with `ramsey_saturated_degree.csv`. Sequence claim: `seqclaim-4af9bb841a31eeeaf27f398e`. Admitted source proposal: `ep_becb6d6a-002c-4c86-80cb-a9f357803287`.
