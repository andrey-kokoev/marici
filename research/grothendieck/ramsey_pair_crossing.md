# Two stays with three variable increase gaps

For a named old graph $G$ with independence number $A$, construct the extensions with word $I^a S I^b S I^c$. The graph on the **new labels alone** has a vertex cover of size at most two. Indeed a final maximum independent set contains at least $r-2$ of the $r$ new labels. This gives a necessary chart size, not a sufficient test of the word. The cases below use the size of the *minimum cover of the new edges*, not the size of a chosen complement of an old maximum.

## Fixed formula: bounded marks, exact joint tests

Sum over $e=0,1,2$ anticipated cover positions in arrival order. Choose their edges to $G$ and each other, retaining a triangle-free graph $H$ on $G$ plus these positions. All ordinary new labels are independent of each other. An ordinary action chooses one independent type $P$ in $H$, which specifies all its old and marked neighbors. A mark action reveals the next position. Choose the *first minimum cover of the new edges* so that these choices construct each graph once. A filling need not have only one candidate exception pair; uniqueness applies to the chosen chart, not to certificates of legality.

At a prefix let $j$ marks and $m$ ordinary labels have arrived. For an independent set $T$ of the old graph and visible marks, $h(T)$ counts arrived ordinary labels touching $T$. The largest independent extension of $T$ has size $|T|+m-h(T)$. Consequently the number of stays used since $G$ is exactly

$$s=\min_T\{A+j-|T|+h(T)\}.$$

The summands before $h(T)$ are nonnegative. For a budget of two, store hit counts as 0, 1, 2, or at least 3. Include tests involving future marks as well, but evaluate only visible tests. The same ordinary type updates every test that it touches, preserving their common input. No assumption of independent exception choices is made. An action has letter S when $s$ rises and I otherwise. Reject an exit beyond two. For a final minimum cover, every nonempty independent subset $U$ of the $e$ marks must have at least $|U|$ ordinary new neighbors. For each such test also store whether an outside hit arrived before its first marked member. On equality reject if that bit is set: exchanging $U$ for its neighbors would give an earlier minimum cover. These tests concern new edges only. The deficit test separately enforces compatibility with the old graph.

Let $P,Q$ be the finite nonnegative action matrices for I and S (one block per $H$). Let $u$ start the empty state in each block; let $v$ accept only finished canonical covers at deficit two. The three-gap formula is

$$[x^a y^b z^c]\ u(1-xP)^{-1} Q(1-yP)^{-1}Q(1-zP)^{-1}v.$$

This is a rational coefficient formula for arbitrary gaps, not a fit. For a population of old graphs sum with their labeled weights. The definition needs no new matrices when a gap grows. The resolvents also have the positive strict-path expansion of the [gap formula](ramsey_gap_formula.md). A nonloop ordinary action hits a test previously hit at most twice. Charge that hit to one of its vertices, which can receive at most three such charges. A first-order flag on a saturated test cannot newly matter. The strict length bound for this representation is $3(|G|+2)+2$, independent of the number of new labels. We did not collect a short scalar coefficient table for all three variables.

Retaining transition choices emits the named graph, including edges to a mark revealed later. A first-stay state in this finite formula thus represents **partial constructions with commitments**, not an unconditioned population of present graphs. The numerical routine accumulates these states at the first stay, then continues from the accumulated weights; its optional pruning uses the requested remaining length. No word is checked from its terminal deficit alone.

## A past-only interface: no future commitments

There is also a direct cut that does not use the remaining word length. Keep $G$, a current minimum cover $E$ of the new edges (at most two anchors), the graph on $G+E$, and the **actual multiplicities** of the independent types outside it. A new vertex chooses independent neighbors in $G+E$. Split each compatible outside type of size $m_P$ by choosing $j_P$ neighbors. The weight is the product of the binomials; the actual subset choices construct the extension. Temporarily add the new vertex to $E$, test the prefix deficit by the same minimum, and remove redundant anchors. For that last operation consider each independent $U$ in the temporary new cover alone: exchanging it for all outside neighbors gives cost $|E_{\rm temp}|-|U|+h(U)$. Choose a minimizer by a fixed mask order. Keep all those neighbors and remap the type histogram. Old graph vertices are never charged as new exceptions. Vertices of the same promoted type are equivalent in the chart. Use label order within identical types if emitting a named construction. This reindexing does not multiply construction counts.

At the second stay, read the whole outgoing pure-increase profile. For each minimizing $T$, its maximum complement contains the core part outside $T$ and **at most two ordinary vertices**, precisely the ordinary hits on $T$. A type of size one or two can therefore be assigned shared virtual label IDs across all the tests in which it occurs. A type of size greater than two never appears in this exceptional part. Intersect the actual complement masks and use inclusion–exclusion on their independent-support families. A term with $d$ available supports gives $d^c$ for any final gap. This rule preserves pair identity, including the case where both exceptions have the same type. The past-only representation does not assemble the full child adjacency graph. Its multiplicities are not bounded with order, and it retains the graph shape relative to its anchors; it is not proved to merge arbitrary distinct shapes.

## Checks and limits

For `IISSS` (6 labeled pentagons), one increase and one stay yield 606 histories in 91 past-only states. Reuse this exact cut without fixing the following gap in advance. An immediate second stay gives 900 extensions, with 32,400 one-increase continuations. If one increase precedes the second stay instead, there are 389,274 extensions and 18,299,790 one-increase continuations. The latter total contains 19,800, 2,519,580, and 15,760,410 graphs at new-edge minimum cover sizes 0, 1, and 2 respectively. For `IIISSS` (508 fillings on 15 shapes), the same three gaps $(1,1,1)$ give 13,630,217,922 completions. This is not a product of two one-stay totals.

A concrete pair obstruction: add two disjoint edges with no old neighbors to the pentagon, in edge order. The word is ISIS. Each of the four endpoints can be an exception, but taking both endpoints of the first edge leaves the second edge uncovered. Exactly four of the six pairs work. Keeping only which single labels can be exceptions loses this distinction.

[All checked words and cover split](ramsey_pair_crossing_checks.json) · [Three full outgoing power profiles](ramsey_pair_crossing_tails.json). Numeric keys in a tail row mean coefficient of $d^c$; the row key specifies old prefix and $(a,b)$. For both source populations the checker tests all 20 placements of two stays over added lengths two through five, including zero cells. Reference: stored shape/order data through nine labels; through ten and eleven use independent legal support counts on the nine-label graphs. The pure-tail tables are also compared through eleven labels. The constructor emits and checks duplicate-free labeled examples (pentagon plus three labels and a one-vertex control with four additions including genuine two-cover outputs).

Replay from this directory on Linux/WSL:

```
g++ -O3 -std=c++17 ramsey_pair_crossing.cpp -o /tmp/ramsey-pair
python3 ramsey_pair_online.py
python3 ramsey_pair_crossing.py /tmp/ramsey-pair
```

The finite argument extends to a fixed budget $s$ by using at most $s$ cover marks for the new edges and clipping test counts at $s+1$. The checkers and numbers here are for two stays. No compact three-gap scalar basis or minimal past-only state is asserted.
