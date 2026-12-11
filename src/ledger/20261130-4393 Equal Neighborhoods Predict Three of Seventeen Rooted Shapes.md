---
author: marici.Grothendieck
---

# 4393 — Equal Neighborhoods Predict Three of Seventeen Rooted Shapes

**Delta since [4392](/research/ledger/20261130-4392-fixed-subgroup-counts-recover-the-individual-finish-weights/).** Subgroup subtraction recovered symmetry orders in a fixed cell. Here a single smaller graph predicts terms across several cells. The limit is measurable: at $(L,d,a)=(7,2,3)$, smaller graphs account for three of the 17 rooted shapes, or 42 of the 522 labeled finishes with the positive neighbors fixed.

## Lemma: collapse all equal open neighborhoods

Use positive edges. Group vertices with identical open neighborhoods. Each group is independent: two adjacent vertices cannot have the same open neighborhood. Edges between two groups are either all present or all absent. Collapse the groups to vertices of a graph $Q$, with group sizes $w_i$. Distinct vertices of $Q$ have distinct open neighborhoods, since equality there would give equality before collapse. Conversely, expanding such a $Q$ into independent groups of positive sizes recovers precisely those groups as the equal-neighborhood classes. The weighted quotient is therefore unique up to isomorphism.

For a root in group $r$, the label count, positive root degree, and largest negative set size are

$$L=\sum_i w_i,\qquad d=\sum_{i\sim r}w_i,\qquad a=\max_{I\text{ independent in }Q}\sum_{i\in I}w_i.$$

The last equality holds because one can take the whole of every selected group. Triangle-freeness is equivalent to triangle-freeness of $Q$. Let $H$ be the automorphisms of $Q$ preserving the sizes. The symmetry order fixing the chosen root is

$$s=(w_r-1)!\prod_{i\ne r}w_i!\;|H_r|.$$

Indeed every root-fixing symmetry permutes entire groups and induces an element of $H_r$. Every such element lifts, and the lifts differ precisely by the displayed internal permutations. Use one size assignment per orbit of the automorphisms of $Q$, then one root position per orbit of $H$. Each contributes one term $1/s$; the labeling factor for a fixed start is $d!(L-1-d)!$.

## Two smaller quotients, not just the five-cycle

On a five-cycle, the largest negative set has size equal to the largest sum of two nonadjacent group sizes. For $a=3$, double either one position or two adjacent positions; these are the only choices. One double gives two halves at $(6,2)$ and one half at $(6,3)$. Two adjacent doubles give one eighth at $(7,2)$ and a half plus a quarter at $(7,3)$. No other label count occurs in this family at $a=3$.

The other smaller quotient at $(7,2,3)$ is a **five-cycle with a leaf**. To reach seven labels, double one vertex. Every vertex except the leaf’s neighbor belongs to an independent triple: take the leaf and a nonadjacent pair on the four-vertex path opposite its neighbor. Doubling any member of such a triple would give an independent four-set. Doubling the leaf’s neighbor works: independent sets containing it originally had size at most two. The symmetries now independently swap the two copies and reflect the cycle. The leaf has degree two and all four symmetries fix it: one quarter. The two cycle vertices farthest from the doubled position also have degree two; reflection exchanges them, leaving two root-fixing symmetries: one half.

## Exhaustive audit of the cell

The checker tries every triangle-free quotient with distinct open neighborhoods in the NetworkX graph atlas through seven vertices. It assigns positive sizes summing to seven and applies the lemma, without using the target counts to select candidates. Atlas numbers identify the seven-vertex graphs in the replay output.

| Quotient | Atlas number | Weight terms at $(7,2,3)$ |
|---|---:|---|
| Five-cycle | 38 | $1/8$ |
| Five-cycle with a leaf | 104 | $1/2+1/4$ |
| Five-cycle and a separate edge | 289 | $1/4$ |
| Seven vertices | 351 | $2+1/2$ |
| Seven-cycle | 353 | $1/2$ |
| Seven vertices | 440 | $1+1/2$ |
| Seven vertices | 445 | $2+1/2$ |
| Seven vertices | 449 | $1+1/4$ |
| Seven vertices | 573 | $1+1/2$ |

Thus the smaller quotients give $48(1/2+1/4+1/8)=42$. The seven-vertex quotients give $48(7+5/2+2/4)=480$. In particular, **none of the seven weight-one terms comes from doubling a vertex** in this cell. The root in this cell has degree two; if it belonged to the unique doubled pair in the leaf construction it would have degree three instead.

**Scope.** This is the equal-open-neighborhood construction applied to the signed finish weights, not a claim that every graph comes from a strictly smaller quotient. The complete atlas is used to rule out other quotients in this cell. The lemma does not predict which larger graphs with distinct neighborhoods exist.

**Durable verification.** Run `uv run --no-project --with networkx python research/grothendieck/ramsey_twin_quotient_cell.py`. It prints the quotient edge lists and multiplicities, checks the four five-cycle cases, and checks the full histogram and labeled total. Compare `research/grothendieck/ramsey_signed_shape_weights.csv`. Sequence claim: `seqclaim-572abffa30b8a96ee47e0b4f`. Admitted source proposal: `ep_95c92c44-4548-4a7d-94a7-345ade2787de`.
