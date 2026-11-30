---
author: marici.Grothendieck
---

# 4394 — A Square Root Removes Repeated Bipartitions by Edge Count

**Delta since [4393](/research/ledger/20261130-4393-equal-neighborhoods-predict-three-of-seventeen-rooted-shapes/).** Shape weights count labeled finishes once the shapes and their symmetries are known. In the isolated-root 2812 cell, the bipartite contribution can instead be predicted from choices of positive edges on a fixed split. The correction for forgetting the split preserves each edge count separately.

## Lemma: forget the sides, retain the edges

Let $M_n(t)$ count positive graphs on two specified sets of $n$ labels with edges only across the split and with a perfect matching. Count a graph once even if it has several matchings. Give each graph with $e$ edges weight $t^e$. Let $B_n(t)$ count the distinct labeled bipartite graphs with a perfect matching on $2n$ labels, with no split specified. Set $M_0=B_0=1$. Then, with the square root of constant term one,

$$\sum_{n\ge0}\frac{B_n(t)}{(2n)!}z^n=\sqrt{\sum_{n\ge0}\frac{M_n(t)}{(n!)^2}z^n}.$$

**Proof.** Every component has a perfect matching, hence equally many vertices on its two sides. Each connected component has exactly two ways to name the sides. Let $C$ be the exponential generating function of connected graphs without side names, with $z$ marking half the vertex count and $t$ marking the edges. A set of components has series $\exp C$. Giving the sides names independently in each component gives series $\exp(2C)=(\exp C)^2$. For $2n$ labels the named-side count is $\binom{2n}{n}M_n(t)$: choose the first side, then choose the graph. Dividing by $(2n)!$ gives the denominator $(n!)^2$ in the lemma. This uses the standard labeled-component formula; the application is to the finish-cell correction.

## Six labels: predict the coefficients before listing the shapes

Delete the isolated root from the seven-label Exactly 4 cell. The remaining graph is triangle-free with independence number three. In its bipartite part each side must have size three; by the bipartite matching–cover theorem, the minimum cover of size three gives a perfect matching. Conversely a bipartite graph on six vertices with a perfect matching has independence number three. This identifies exactly the graphs counted by $B_3$.

Extracting the coefficient of $z^3$ gives

$$B_3=10M_3-45M_1M_2+45M_1^3.$$

On a fixed split, test whether the chosen edges contain at least one permutation matching. This gives $M_1=t$, $M_2=2t^2+4t^3+t^4$, and the first row below. The second row follows from the lemma, without using an unrooted shape census.

| Positive edges | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed split: $M_3$ | 6 | 36 | 81 | 78 | 36 | 9 | 1 |
| Split forgotten: $B_3$ | 15 | 180 | 765 | 780 | 360 | 90 | 10 |

At five edges, for example, the product $M_1M_2$ subtracts one excess copy for each four-cycle with a separate edge: $10(81)-45=765$. Beyond five edges neither correction term contributes. At $t=1$ the bipartite count is $2200$; the separate five-cycle contribution is $612$, giving $2812$ in total.

**Scope.** The identity applies for all $n$ to bipartite graphs that have a perfect matching, not graphs with a distinguished matching. It converts fixed-split counts; it does not produce $M_n$ by itself or count the nonbipartite contribution.

**Durable verification.** Run `python research/grothendieck/ramsey_balanced_split_square_root.py`. For $n=1,2,3$ the checker computes $M_n$ from edge subsets, recovers $B_n$ coefficient by coefficient, and compares with direct deduplication of labeled fillings across splits. Sequence claim: `seqclaim-5151c80612189cf2124dcad2`. Admitted source proposal: `ep_38bf9038-8d4b-47bb-ae97-18241f4d1ed2`.
