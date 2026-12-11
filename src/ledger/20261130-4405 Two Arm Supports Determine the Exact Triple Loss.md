---
author: marici.Grothendieck
---

# 4405 — Two Arm Supports Determine the Exact Triple Loss

**Question:** After all singleton and pair tests pass, how many boards fail a triple test? [4404](/research/ledger/20261130-4404-exclusive-arm-collisions-give-the-first-pair-loss/) gave the leading term. This entry counts the full loss without counting any board twice.

## Support lemma

The support of an outside vertex is its set of incident arm labels. Assume every arm row is independent in the triangle-free outside graph $B$. After the singleton and pair tests, all supports are nonempty and each singleton support occurs at most once. For a pair of arms $i,j$, let $d$ be the number of vertices with support exactly $\{i,j\}$. Let $u,v$ be the indicators for the presence of vertices with supports $\{i\},\{j\}$ respectively. Let $e=1$ if both singleton vertices exist and are **nonadjacent** in $B$, and zero otherwise. The number of failed triples with arm union $\{i,j\}$ is

$$w_{ij}=\binom d3+(u+v)\binom d2+ed.$$

**Proof.** A failed independent triple meets at most two rows, and any two of its vertices must meet at least two. Thus its arm union is a unique pair. Choose three double supports, two doubles and one singleton, or one double and both singletons. Vertices sharing a row cannot be adjacent. Only in the last case is a separate nonadjacency test needed. Three singletons cannot fit on two rows. This proves the formula. Moreover triples on *different* arm pairs can share at most one vertex: two shared vertices would both have to use the same singleton support.

**Count boards, not witnesses.** Choose the complete set of vertices with support size one or two and assign their supports once. Discard repeated singletons and nonindependent rows. Keep the assignment if $\sum_{i<j}w_{ij}>0$; do not multiply by this sum. Fill the remaining columns with support size at least three, preserving row independence. These columns cannot create a new failed triple. Every board in the triple-loss layer has a unique such decomposition, even when several arm pairs contribute. To count the fillings, process one row at a time and track the vertices seen at least once, twice and three times. This gives a positive sum for any outside size; it does not require inclusion–exclusion on triples.

## Four outside vertices: an exact strip

For $m=4$ the number of boards lost first at the triple test, summed over labeled triangle-free $B$, is

$$D_{4,3}(a)=\binom a2\big(644\cdot2^{a-2}-611\big)\qquad(a\ge2).$$

**Proof.** Any two triples on four vertices share at least two vertices. By the lemma **all failed triples on a given board use the same arm pair**. Choose that pair. There are two disjoint cases.

1. **Some vertex uses an arm outside the pair.** It is the unique fourth vertex (four label choices); the other three form the only failed triple. Its support outside the pair is any nonempty subset of the other arms. This guarantees it is covered and cannot duplicate a singleton on the pair. On the pair, the three triple vertices have 13 possible labeled assignments: all double (one), one singleton and two doubles (six), or two distinct singletons and one double (six). There are no edges within the triple. The fourth vertex can be joined in $B$ to any subset of the triple vertices with which it shares no arm. Summing these choices over its support on the pair gives 161 per designated triple: if it takes neither arm there are $13\cdot8=104$ choices; if it takes both there are 13; for one specified arm there are 13 choices plus 9 extra choices for the possible edge to the vertex exclusive to the opposite arm (three choices for that singleton and three legal assignments of the other two). Both arm choices therefore give 44. Total contribution per arm pair: $644(2^{a-2}-1)$.
2. **No vertex uses another arm.** With four doubles there is one board. With three doubles and one singleton there are eight. With two doubles and two distinct singletons there are twelve assignments, each with two choices for the edge between the singleton vertices. Fewer doubles would force a repeated singleton. All 33 boards fail a triple. Exactly 12 have two failed triples (the two singletons are adjacent), and the other 21 have four. Counting each board once gives the constant $33-644=-611$ in the formula.

At $a=6$ the total is **145395** boards, not triple incidences. Of these, 144900 have one failed triple, 180 have two and 315 have four. At $a=7$ the formula predicts **419937**. This is a loss after the pair tests, not the number of successful finishes. When $a>m$ the root needs no additional test; otherwise a child count must also enforce $\alpha(B)<a$.

**Replay.** Run `python research/grothendieck/ramsey_saturated_triple.py`. It computes the witness histogram by the support lemma and compares its total on each outside graph with a separate matching-state count for $(m,a)=(3,4),(4,5),(4,6)$. A third enumeration splits the four columns by support size and checks the strip. Sequence claim: `seqclaim-df3f81b07875aaa72e6f0e28`. Admitted source proposal: `ep_5a9806f8-e6be-4ec7-bae2-c1128013af56`.
