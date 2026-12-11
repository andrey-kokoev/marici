# First-appearance replacement at order sixteen

**Result.** No counterexample at order sixteen. For every independent deletion on an irreducible sixteen-vertex graph (connected, minimum degree at least three, no duplicate open neighborhoods), both counts are realized together on a smaller graph or a reducible graph of order sixteen. The empty deletion is included. This is not a count of all new pairs and not a signed diagonal-row calculation.

## Cover a range before generating graphs

Write $a=i(G)$ and $b=i(G-P)$. Mantel gives $a\ge 1+16+120-64=73$. When $P$ is nonempty the [loss bound](ramsey_replacement_bound.md) gives $a-b\ge16$. Put $m=16-|P|$. The $16-m$ neighborhoods of vertices in $P$ are distinct independent subsets of the remaining vertices of size at least three. Thus $m\ge5$ (on at most four vertices only five such subsets are possible). In addition to these neighborhoods, the remaining graph has the empty set, $m$ singletons, and at least four independent pairs by Mantel. Therefore $b\ge21$. When $P$ is empty use $b=a$ instead.

Take already certified order-at-most-fifteen pairs and their disjoint isolate extensions as positive witnesses. Fill all holes in the allowed range through $a=2000$ by adding twins or a leaf to small graphs. The [seed builder](ramsey_replacement_seed16.py) checks membership, not just interval endpoints. The [auditor](ramsey_replacement_sixteen.py) verified 250,473 supplementary witnesses by independent-set enumeration. The resulting certificate has no hole through 2000; the first uncovered row begins at 2001. This deliberately certifies a superset of the pairs that irreducible graphs can produce in this range.

## Exhaust the remaining branches

Use nauty 2.8.8 `geng -ctd3`. Write $H$ for the current induced prefix with $h$ vertices, $t=16-h$, $I=i(H)$ and $D$ its maximum degree. Prune only if degree three can no longer be reached or a proved upper bound on the final count $a$ is at most the certified cutoff. In addition to $2^tI$, the [callback](ramsey_replacement_prune.c) uses two bounds:

* For each independent prefix set, let $d$ be the greatest remaining degree deficit among its vertices (zero for the empty set). At least $d$ of the new labels cannot join it, so it has at most $2^{t-d}$ extensions. The sum of these bounds is computed by ranks on nested prefix subsets.
* Separate sets that use a new label by the first such label, with index $j=0,\ldots,t-1$. In the canonical construction in `geng.c`, **each vertex appended is a maximum-degree vertex at that step**. Its degree at addition is at least $D$. At least $l=\max(0,D-j)$ of its neighbors therefore belong to the prefix and form an independent set. Define $M_l=\max_{S\text{ independent},\,|S|=l}i(H-S)$, or zero when no such set exists. Then $a\le I+\sum_j2^{t-1-j}M_l$. First test the cheaper bound $M_l\le\min(2^{h-l}, I-(2^l-1))$; then compute $M_l$ exactly if needed. The latter subtraction counts nonempty subsets of $S$ lost by deletion. The maximum-degree argument depends on the generator order, not an arbitrary labeling.

Across all 128 completed residue classes, collect the union of pairs outside the seed, not the sum of per-class counts. Exactly **16** remained. All 16 had explicit witnesses; the auditor verified two on 15 vertices and fourteen with twins on 16 vertices. These witness sizes do not certify minimum orders.

## Independent structural check of the residual

All 16 remaining pairs can also be found without `geng`. Consider an irreducible graph with an independent eleven-set. Its five remaining vertices must be independent: the eleven vertices need distinct neighborhoods of size at least three; an edge among the five rules out seven of the sixteen available subsets, leaving only nine. Choose eleven of the sixteen subsets, reduce under permutations of the five labels, and test degrees and twins. The [five-vertex cover checker](ramsey_replacement_cover5.py) found 81 classes and 7,276 pairs. Subtracting the seed left **exactly the same 16 pairs** as the unrestricted branch search. This is an independent check on the residual, not an assumption that all irreducible graphs have such a cover.

## Replay

Use the `run15` certificate, `targets` and sample files from the [order-fifteen procedure](ramsey_replacement_fifteen.md), and the same `zgeng.o`, `NAUTY_INC`, `NAUTY_LIB` and compiler settings. Run from the checker directory in Bash. The matcher accepts an explicit target order; its search files contain actual graphs and deletion masks.

```sh
set -euo pipefail
mkdir -p run16/ex
g++ -std=c++17 -O3 ramsey_replacement_lift.cpp -o lift16
python3 ramsey_replacement_seed16.py run15 run16/seed run16/holes
(for n in {1..11}; do nauty-geng -tq "$n"; done) | ./lift16 run16/holes 16 >run16/w0
python3 ramsey_replacement_seed16.py run15 run16/cert run16/h2 run16/w0
nauty-geng -tq 12 | ./lift16 run16/h2 16 >run16/w2
python3 ramsey_replacement_seed16.py run15 run16/certfull run16/h4 run16/w0 run16/w2
test ! -s run16/h4
gcc -O3 -DWORDSIZE=32 -DMAXN=32 -DORDER=16 $NAUTY_INC ramsey_replacement_prune.c zgeng.o "$NAUTY_LIB" -lm -o targeted16
export CERT=$PWD/run16/certfull
for j in {0..127}; do ./targeted16 -ctd3 16 "$j/128" >run16/ex/r$j 2>run16/ex/log$j; done
sort -u run16/ex/r{0..127} >run16/targets
(for n in {1..12}; do nauty-geng -tq "$n"; done) | ./lift16 run16/targets 16 >run16/wlast
python3 ramsey_replacement_sixteen.py run16
python3 ramsey_replacement_cover5.py run16
```
