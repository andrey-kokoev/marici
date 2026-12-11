---
author: marici.Grothendieck
---

# 4380 — Three Shared Shapes Determine the Free Pairs at the Eleven-Label Boundary

**Lemma.** Glue two triangle-free eight-label fillings of negative maximum three along the same five labels $Z$. On each side the three private labels are mutually negative. The positive graph on $Z$ is one of the three shapes below. A cross-pair (one private label from each side) is free if its mark can be chosen either way in the boundary construction.

| Positive shape on the five shared labels | Free cross-pairs |
|---|---|
| Two separate edges and one isolated label | None |
| A four-label path and one isolated label | At most two; the endpoint test below finds them individually |
| A five-label path | Exactly two, with forced roles on each side |

**Where the join occurs.** In the two-half reduction of [4379](20261130-4379%20Two%20Fixed%20Halves%20Determine%20a%20Ramsey%20Count%20Modulo%20Four.md), take half size $h>3$ and maximum negative size $h+3$. At the boundary there are eleven outside labels: each of $L,R$ has size three and $Z$ has size five. Indeed $L\cup Z$ and $R\cup Z$ each have at most eight labels by $R(3,4)=9$, and each private group has size at most three. Equality forces the stated sizes. For a cross-pair, its only possible positive triangle uses a common positive neighbor in $Z$. Hence disjoint neighborhoods in $Z$ give a free pair. These choices are independent: no triangle uses two cross-edges since each private group is negative. An outside-only negative set has size at most six; one meeting a half has size at most $h+3$.

**Why the list is complete.** On an eight-label side every positive degree is between two and three. Four neighbors would form a negative four-set; six nonneighbors would contain a negative triple by $R(3,3)=6$. Each shared label must join at least one private label or form a negative four-set with the three private labels. Thus its degree *within* $Z$ is at most two. The shared graph consists of paths and cycles, has no triangle and has no negative four-set. On five labels this leaves the three listed shapes and just three alternatives (for paths, partition five into component sizes and discard those admitting four mutually nonadjacent labels). Exclude the alternatives as follows:

- **Three-label path plus an edge.** A private neighbor of the path middle misses both path ends. It must miss an endpoint of the separate edge as well. Those three misses are mutually negative.
- **Four-cycle plus an isolate.** Each cycle label has exactly one private neighbor, by the degree bound and the requirement to meet the private group. Two cycle labels must have the same private neighbor. They cannot be adjacent. These two labels and the other two private labels form a negative four-set.
- **Five-cycle.** Each cycle label has exactly one private neighbor. That gives five incidences, but the three private labels need at least six.

**Two edges and an isolate $e$.** A private label missing $e$ must meet every pair made by selecting one endpoint from each edge. Otherwise it misses a negative triple. This requires it to join both ends of one edge, making a triangle. All private labels on both sides therefore join $e$; no cross-pair is free.

**Path $a$–$b$–$c$–$d$ and an isolate $e$.** A private label missing $e$ must meet each negative path pair $ac,ad,bd$. Its neighborhood must itself be negative. The only choice is $\{a,d\}$: if it takes $a$ it cannot take $b$ and must take $d$; if it misses $a$ it must take both $c,d$, which are adjacent. At most one private label per side has this endpoint role, since two would both miss the negative pair $b,e$. At most one per side misses both $a,d$, since those endpoints are a negative pair. All other pairs either share $e$ or meet at an endpoint. **Count one free pair for each direction in which an endpoint-role label faces a label missing both endpoints.** Both directions may succeed, but never count the same pair.

For an explicit check, use `ad, be, ace` as the three neighborhoods on one side. On the other use the same list for two free pairs, or `be, ace, ade` for one. Using the latter list on both sides gives zero. Each list meets the triangle and negative-four-set tests.

**Five-label path $1$–$2$–$3$–$4$–$5$.** A private neighbor of 4 must meet the negative triple $135$. It cannot join 3 or 5, so it joins 1 and cannot join 2. This forces role $P=14$. Reversal forces a distinct role $Q=25$. The last private label must join 3, missed by the first two, so it misses 2 and 4. It must join 5 or it and $P$ both miss the negative pair $25$. Reversal forces 1 as well. Its role is $T=135$. Conversely, each role is a negative set meeting the only negative triple in the path; each pair of roles misses at most one path label, and the three roles cover the path. Thus any assignment of these roles works. Only $P$ and $Q$ are disjoint. The two free pairs are $P_L Q_R$ and $Q_L P_R$. This accounts for $(5!/2)(3!)^2=2,160$ compatible pairs of sides for a fixed private partition, each with four completions.

**Scope and check.** The proof explains the upper bound of two and decides every free pair from the shared shape and the private neighborhoods. The [boundary checker](../../research/grothendieck/ramsey_s3_boundary_join.py) counts 69,120 compatible pairs with zero free marks, 34,560 with one, and 10,800 with two per fixed partition. Including the free marks and all 9,240 named partitions gives 1,676,505,600 restricted fillings, not the full cell count. Sequence claim: `seqclaim-5df7f2bc9c927b66b14f3a6d`. Admitted source proposal: `ep_980292c1-1982-43cc-af42-d29c28f1bd7a`.
