---
author: marici.Grothendieck
---

# 4386 — Minimum Covers Give the Overlap Corrections for a Diagonal Arrow

**Lemma.** Let $G$ be a triangle-free positive graph on the old labels $V$, with largest negative set of size $a\ge1$. A new label has a triangle-safe attachment when its positive neighborhood is a negative set in $G$. Let $D(G)$ count the attachments for which the largest negative set grows to $a+1$. For a graph $H$ with negative maximum $a$, let $\mathcal C(H)$ be its minimum vertex covers: the smallest sets of labels that touch every positive edge. Define

$$
c(H)=\sum_{X\subseteq V(H):\ X\subseteq C\text{ for some }C\in\mathcal C(H)}(-1)^{|X|}.
$$

Count each $X$ once, even if several covers contain it. Let $I(H)$ count all negative subsets of $H$, including the empty set. Then

$$
D(G)=\sum_{U\subseteq V:\,\alpha(G[U])=a} c(G[U])\,I(G[V\setminus U]).
$$

The formula separates the correction **inside** a union of missed sets from the attachment count **outside** it. It makes the correction a property of the induced graph on the union, not of the rest of the parent.

**Proof.** A triangle-safe neighborhood raises the negative maximum if and only if it misses at least one negative $a$-set. It cannot raise the maximum by more than one. Apply inclusion-exclusion to these missed-set events, as in the shared-parent count of [4365](20261129-4365%20New%20Rows%20of%20a%20Shared%20Ramsey%20Parent.md), and collect together the nonempty families whose union is $U$. Their common event is that the neighborhood lies outside $U$, giving $I(G[V\setminus U])$ choices.

In $H=G[U]$, the negative $a$-sets are precisely the complements of the minimum covers. The chosen sets have union $U$ if and only if their covers have empty intersection. For a nonempty family $\mathcal F$ of covers the indicator of empty intersection is $\sum_{X\subseteq\cap\mathcal F}(-1)^{|X|}$. Insert this into the signed sum of families and interchange the sums. For fixed $X$, the signed sum over nonempty families of covers that contain $X$ is one if any cover contains $X$, and zero otherwise. The resulting coefficient is $c(H)$.

## The first four terms for $a=5$

Ignore isolated labels in the shape names. The table lists every nonzero coefficient through union size seven.

| Size of union | Positive shape inside the union | Coefficient |
|---:|---|---:|
| 5 | No edges | $+1$ |
| 6 | One edge | $-1$ |
| 7 | Two separate edges | $+1$ |
| 7 | Four-cycle | $-1$ |

On five labels the cover is empty. On six labels the minimum cover has size one. All edges meet one center, with two choices of center only for a single edge. The alternating sum is one minus the number of centers.

On seven labels form a graph $K$ whose edges are the minimum cover pairs, with only their endpoints as vertices. The coefficient is $1-|V(K)|+|E(K)|$. The positive graph on the union has two disjoint edges: otherwise all edges meet one label or form a triangle, and neither is possible. Every cover pair chooses one endpoint of each disjoint edge, so $K$ is a nonempty subgraph of a square. The coefficient is nonzero only if $K$ is the whole square ($+1$) or two opposite edges of that square ($-1$). In the first case no further positive edge can meet all four covers, so the original positive graph has just the two separate edges. In the second case all positive edges must run between the two disjoint cover pairs, and both additional edges are needed to exclude the other two cover choices. This gives the four-cycle. Thus a pairwise subtraction does not even give the correct sign for every seven-label union.

## The 13-to-14 diagonal

Use $a=5$. Sum over one representative per 13-label parent shape, weighted by $13!/|\operatorname{Aut}(G)|$. The [overlap checker](../../research/grothendieck/ramsey_14_diagonal_overlap.rs) reads the complete 13-label $(3,6)$ graph6 catalogue, excludes parents with no negative five-set, and evaluates the union formula. It builds no 14-label child. The [flow data](../../research/grothendieck/ramsey_core_flow.csv) supplies an independent comparison via the parent extension totals.

| Union shapes | Signed labeled contribution |
|---|---:|
| Five labels, no positive edge | 1,880,814,036,455,434,080 |
| Six labels, one positive edge | −1,819,871,889,661,425,600 |
| Seven labels, two separate positive edges | 358,101,404,514,453,600 |
| Seven labels, positive four-cycle | −67,616,020,027,155,600 |
| Unions of eight through thirteen labels | 15,203,642,884,196,760 |
| **Diagonal into 14 labels, Exactly 6** | **366,631,174,165,503,240** |

**Scope.** This gives an exact correction rule and four local shapes, not a short construction for the entire arrow. The larger unions have a nonzero net contribution and still require a catalogue calculation here. The rule does not compute the vertical arrow. The [HTML diagonal arrow](../../research/grothendieck/ramsey_factorized_core.html#diagonal-overlap-14) links to the split without changing the displayed count. Sequence claim: `seqclaim-5587fd982a09a7348b8ddcad`. Admitted source proposal: `ep_09eaf7b8-3e72-4f56-b116-ae1e6a6503bb`.
