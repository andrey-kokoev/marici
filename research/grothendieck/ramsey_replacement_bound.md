# A replacement criterion from the loss under deletion

**Question:** When do the two counts themselves force a reduction?

**Answer:** Let a triangle-free graph $G$ on $n\ge2$ vertices and an independent set $P$ realize $a=i(G)$ and $b=i(G-P)$. If $0<a-b<n$, some last step is available: disjoint union, leaf, two neighbors, or duplication of a vertex with the same open neighborhood. No replacement by a different realization is needed in this range.

**Proof.** A disconnected graph splits. In a connected graph that resists all four rules, every vertex has degree at least three and no two vertices have the same open neighborhood. Fix $v\in P$, and let $S$ consist of the vertices outside the closed neighborhood of $v$. Independent sets containing $v$ are in bijection with independent sets of $G[S]$. There are at least $n$ of the latter:

* Use the empty set and all $|S|$ singletons.
* For each neighbor $u$ of $v$, use $N(u)\setminus\{v\}$. This lies in $S$ and is independent by triangle-freeness. It has at least two elements by the degree condition. Two neighbors cannot give the same set, since they would then be twins.

We have counted $1+|S|+\deg(v)=n$ different independent sets. They all give sets lost when $P$ is deleted. The nonempty subsets of $P\setminus\{v\}$ are also lost and do not contain $v$. Thus any realization that resists reduction must satisfy

$$a-b\ \ge\ n+2^{|P|-1}-1.$$

Also $b\ge 2^{\deg(v)}\ge8$: all subsets of $N(v)$ survive. Neither argument treats $b=0$ as an actual independent-set count; that is a separate formal base.

**Sharpness of the local argument.** For $m\ge3$ take an independent $m$-set $S$ and a vertex $v$ on the same side of a bipartite graph. On the other side put one vertex for each subset $T\subseteq S$ of size at least two, joined exactly to $v$ and the elements of $T$. This connected graph has minimum degree at least three and distinct open neighborhoods. Its order is $1+m+(2^m-1-m)=2^m$. For $P=\{v\}$ exactly $2^m$ independent sets are lost, since all subsets of $S$ can join $v$. Equality $a-b=n$ is therefore possible on a graph that itself admits no reduction. This does not rule out a different graph realizing the same pair.

**Finite check of the full replacement conjecture.** `python research/grothendieck/ramsey_replacement_test.py 11` requires python-igraph and rustc. Up to order ten the driver builds isomorphism representatives by independent-neighborhood extensions and BLISS. For the last vertex the Rust checker tries all admissible minimum-degree extensions, retaining duplicates harmlessly. These suffice since every graph has a minimum-degree vertex to delete. For each independent deletion it computes both ranks by the independent-set recurrence on masks. It subtracts all smaller-order pairs and all same-order pairs with a reducible realization from the candidate obstructions. At order eleven ($k=12$) there are **zero** residual positive pairs. This tests first appearances only, not signed support of a full row.

**Independent catalogue test, order twelve.** The checker also accepts graph6 via `--graph6`. With `nauty-geng` 2.8.8 and Bash, run:

```sh
rustc -O -C overflow-checks=yes research/grothendieck/ramsey_replacement_test.rs -o replacement
( set -e; echo '?'; for n in {1..12}; do nauty-geng -tq "$n"; done ) > through12.g6
./replacement 12 --graph6 < through12.g6
```

The catalogue had 1,381,903 records (SHA-256 `9355bac4363ed8ebcba7ef8789d370171053426d497cca23aab1f3fb5f3a2986`), including 1,262,180 graphs at order twelve. All 70,560 pairs from smaller orders were excluded from the first-appearance test. There were 142,340 new pairs with a reducible witness and none without one. Among the new pairs, 445 had $P=\varnothing$ ($a=b$). As a control the order-eleven prefix reproduced zero obstructions and 46,802 new positive pairs. The test groups by both coordinates before deciding if a pair is an obstruction; it does not require every graph at that order to be reducible.

**Order thirteen.** Generate the order-thirteen catalogue in 32 disjoint `nauty-geng` shards. The [shard checker](ramsey_replacement_shard.cpp) sets separate bits for smaller order, reducible at the target order, and irreducible at the target order. The [merge](ramsey_replacement_merge.py) combines these bits for each exact pair across all shards before testing for exceptions. Replay in Bash with `nauty-geng` 2.8.8 on the path, from the directory of the checkers:

```sh
set -euo pipefail
g++ -std=c++17 -O3 ramsey_replacement_shard.cpp -o scan
mkdir -p run13
(echo '?'; for n in {1..12}; do nauty-geng -tq "$n"; done) | ./scan 13 >run13/old
for j in {0..31}; do nauty-geng -tq 13 "$j/32" | ./scan 13 >"run13/s$j"; done
python3 ramsey_replacement_merge.py run13/old run13/s{0..31}
```

There were 20,797,002 order-thirteen graphs and 1,381,903 smaller graphs. The result was 212,900 old positive pairs, 438,801 new pairs with a reducible witness (808 equal-coordinate), zero new pairs with both witness types, and zero exceptions. Thus *every* pair from an irreducible order-thirteen graph already has a smaller realization. The same implementation reproduced the order-twelve totals from the Rust checker. This does not assert the stronger property at all orders.

**Order fourteen: two pairs require the same-order alternative.** We need only test pairs from graphs that themselves resist all reductions. Generate connected triangle-free graphs of minimum degree at least three, then reject graphs with duplicate neighborhoods. Of 29,123,001 generated representatives, 17,339,811 pass this filter. They realize 101,587 distinct positive pairs. Exactly two are absent from the 651,701 positive pairs through order thirteen: $(602,535)$ and $(606,539)$. Both have reducible order-fourteen witnesses. The [verifier](ramsey_replacement_fourteen.py) checks these by direct independent-subset enumeration. This disproves the strictly-smaller replacement claim, but the proposed smaller-*or*-simpler conjecture passes. We did not compute the full order-fourteen diagonal or all new pairs.

With `run13` and `scan` as above (rebuild `scan` for order fourteen), replay:

```sh
mkdir -p run14
for j in {0..31}; do nauty-geng -ctd3q 14 "$j/32" | ./scan 14 --hard-only >"run14/s$j" 2>"run14/c$j"; done
python3 ramsey_replacement_fourteen.py run13 run14
```

**Unanswered:** The bound does not settle $P=\varnothing$ or replacement for the entire range $a-b\ge n$. It gives a necessary condition on each possible obstruction, not a proof of the universal conjecture.
