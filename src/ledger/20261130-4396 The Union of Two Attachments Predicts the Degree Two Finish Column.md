---
author: marici.Grothendieck
---

# 4396 — The Union of Two Attachments Predicts the Degree Two Finish Column

[4391](/research/ledger/20261130-4391-signed-starts-carry-forward-but-finishes-need-their-own-rules/) identified two opposite tests for a pair of attachments. [4395](/research/ledger/20261130-4395-edge-incidences-verify-both-signed-pair-counts/) checked the aggregate signed counts but not a degree column. We can now predict the entire $d=2$, Exactly 5 column from the graph on $L-3$ labels. The key is to group attachment pairs by their **exact union**, not by a largest negative set they happen to miss. No overlap correction is needed.

**Lemma 1 (finish test).** Fix the root and its two specified positive neighbors. Let $B$ be the positive graph on the remaining labels and let $b=\alpha(B)$, the largest negative set size. The two specified neighbors cannot join each other. Their attachments to $B$ are an ordered pair of independent sets $A_1,A_2$. Write $U=A_1\cup A_2$. Then the completed graph has largest negative set size

$$\max\{1+b,\;2+\alpha(B-U)\}.$$

The root and a maximum negative set in $B$ attain the first term. Without the root, a negative set using at most one of the two neighbors cannot exceed that term. A negative set using both can take exactly an independent subset of $B-U$. These cases exhaust the possibilities. Thus to finish at $a$ one needs either $b=a-2$ and $\alpha(B-U)=b$, or $b=a-1$ and $\alpha(B-U)<b$.

**Lemma 2 (exact-union weight).** The number of ordered independent attachment pairs with union exactly $U$ is zero if $B[U]$ is not bipartite. Otherwise it is

$$3^{i(U)}2^{c(U)},$$

where $i$ counts isolated vertices and $c$ counts components that contain an edge in $B[U]$. An isolated vertex can belong to the first arm, the second arm, or both. A vertex on an edge cannot belong to both: its neighbor would then have no arm available. The ends of every edge must lie on opposite arms, and a connected bipartite component with an edge has two such assignments. Multiply the independent choices. The empty union has weight one. The unrestricted sum over $U$ equals $I(B)^2$, where $I$ counts all independent subsets, including the empty set.

**Prediction.** For each smaller triangle-free shape $B$, sum the exact-union weights passing Lemma 1. Multiply by $(L-3)!/|\operatorname{Aut}(B)|$ for the labelings of $B$. Do not divide by two: the two neighbors have specified labels. At $L=7$, the smaller maximum-three shapes contribute $6\cdot7+12\cdot4+4\cdot4=106$; the empty four-vertex graph contributes $4^4-1=255$. Their sum is 361. At $L=8$ the same rule gives $7360+25395=32755$. At $L=12$ the first contribution vanishes: a triangle-free graph on nine vertices cannot have maximum negative set size three. At $L=17$ even the second vanishes: a triangle-free graph on fourteen vertices cannot have maximum negative set size four. These cutoffs concern degree two, not the other root degrees.

**Scope and verification.** `research/grothendieck/ramsey_two_arm_union.rs` takes complete smaller $R(3,6)$ graph6 catalogues, which contain all the needed graphs with $b=3,4$. It checks the unrestricted $I(B)^2$ identity per contributing shape and constructs no child. Compile with `rustc -O`, pass $m=L-3$ as the argument and the decompressed size-$m$ catalogue on stdin (empty stdin for $m=0$). `research/grothendieck/ramsey_two_arm_union.csv` records both contributions for all 16 displayed rows. All totals match `d2_a5` in `ramsey_signed_exact5.csv`, which counts on $L$ labels. The exact-union weight counts ordered pairs for any $B$; it does not by itself count three attachments. Sequence claim: `seqclaim-ee09e3b586c3c9f010e382ae`. Admitted source proposal: `ep_89249a54-6128-4e3c-8906-834a8be9bdd9`.
