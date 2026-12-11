---
author: marici.Grothendieck
---

# 4372 — A Reversible Code for the 126 Root Attachments

**Sublemma.** Fix labels 1 through 7 in their stated order. Draw positive pairs as edges. Require no triangle and no independent four-set. In the source, root 7 has neighbors 1 and 2; each has exactly two neighbors among `3456`. In the target, the positive neighbors of 7 form one triple of `123 | 456`, and the other triple induces a path. There is an explicit label-dependent bijection. Neither an orbit-size division nor a search for a perfect matching is needed.

**Code.** Choose a label $p$ in `456`, a label $l$ in `123`, a bit $b$, and an ordered pair of symbols from `0,1,2`, excluding `00` and `11`. There are $3·3·2·7=126$ codes.

## Decode the target

If $b=0$, the positive triple is `123`, the path middle is $p$, and $l$ joins the middle. If $b=1$, reverse the triples and exchange the roles of $p,l$. The two remaining positive labels, in increasing order, attach to the leaves as instructed by the symbols: `0` means the smaller leaf, `1` the larger, `2` both.

These rules are necessary: every path vertex must meet the positive triple or complete an independent four-set with it. A label meeting the middle cannot meet a leaf. At most one positive label can miss both leaves, since two such labels with the leaves would form an independent four-set. Thus exactly one joins the middle and the others must cover both leaves. These tests are also sufficient: an independent set using both leaves has at most one positive label; a single path vertex misses at most two positive labels. This recovers the symbols and all positive pairs uniquely.

## Decode the source

Write $u<v$ for the other two members of `456`. Start with the matching $M=\{3p,uv\}$. Let $X,Y$ be the respective neighbor sets of labels 1 and 2 inside `3456`.

- **$l=1$ or $2$.** Add a middle edge joining `3` (bit 0) or $p$ (bit 1) to $u$ ($l=1$) or $v$ ($l=2$). The resulting path has three independent pairs. Name its endpoint pair `2` and its other independent pairs `0,1` in lexicographic order. The two symbols specify $X,Y$. Distinct pairs always work. Equal pairs work only for the endpoints: their complement is then a positive edge. Thus precisely `00` and `11` are forbidden.
- **$l=3$, symbols `22`.** Use the square whose missing pairs are $3p$ and $uv$. Let $X=\{3,p\}$ for bit 0 and $X=\{u,v\}$ for bit 1. Use the other pair for $Y$.
- **$l=3$, different symbols.** Use the two edges of $M$. Both $X,Y$ must choose one endpoint of each edge, and the choices cannot be identical. For $X$, choose `3` or $p$ on the first edge according to bit 0 or 1. On the second choose $u$ or $v$ according to the first symbol other than `2` (0 or 1). To get $Y$ from $X$, switch the chosen endpoint on the first edge only for codes `02,12`; on the second only for `20,21`; on both for `01,10`.

To read a source, note that `3456` permits neither a triangle nor an independent triple (the latter would extend by the root). Its graph is therefore two separate edges, a four-vertex path, or a square. Recover $M$ as its two edges, its unique perfect matching, or its two missing pairs, respectively. The partner of `3` gives $p$. The middle edge in the path case, or the choices $X,Y$ in the other two cases, reverse the rules above. In all three cases $X,Y$ are independent pairs and together meet every independent pair in `3456`; these are exactly the remaining legality tests.

**Scope.** This supplies the $126/18=7$ part of the comparison $522/18=22+7$. It does not identify 126 unlabeled shapes, prove an incidence-only correspondence, or settle the other 396 cases.

**Durable verification.** The [local encoder and target decoder](../../research/grothendieck/ramsey_126_incidence_bijection.py) also generate source and target sets independently by full child legality. The check found 126 distinct source codes and reproduced the entire target set. Sequence claim: `seqclaim-c150898acdc27dd473ae1c37`. Admitted source proposal: `ep_34317a24-414f-4a20-a9cb-74f839f5972e`; graph ledger head: `38dc71e5cce8be505e7603e2033edd90626c8f49ca66b956483bfdc4f2a368ce`.
