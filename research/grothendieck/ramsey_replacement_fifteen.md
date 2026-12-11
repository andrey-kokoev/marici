# The first-appearance replacement test at order fifteen

**Result.** There is no order-fifteen counterexample. This is a test of the [smaller-or-reducible conjecture](ramsey_replacement_bound.md), not a census of new diagonal pairs or a signed-coefficient calculation.

**Only possible obstructions.** Use `geng -ctd3`: every graph needing a replacement is connected, triangle-free, and has minimum degree at least three. Skip graphs with duplicate open neighborhoods. Let $a=i(G)$, $b=i(G-P)$, and allow $P$ to be empty. Mantel's edge bound gives $a\ge 1+15+105-56=65$. If $P$ is empty then $b=a$. Otherwise $a-b\ge15$ by the distinct-neighborhood argument. Also $b\ge20$. Indeed, in the complement of $P$ (the remaining vertex set, not a graph complement), of size $m$, each vertex of $P$ supplies a different independent set of size at least three: its open neighborhood. If $m\le4$, at most five such sets exist, not the required $15-m$. Thus $m\ge5$. The remaining graph contains at least four independent pairs by Mantel. Counting the empty set, the $m$ singletons, these pairs and the $15-m$ neighborhoods proves the bound.

**Positive certificates first.** Build a seed set from pairs through order thirteen; also allow a disjoint isolate, edge or two isolates. These produce smaller or explicitly reducible witnesses. Supplement the seed with reducible graphs sampled at order fifteen (the sample is used only for positive witnesses). Check membership for each allowed $b$ separately. The seed covers every allowed pair for $65\le a\le515$. If a partial graph on $h$ vertices has $I$ independent sets, no induced extension to order fifteen can have more than $2^{15-h}I$. Hence a whole subtree can be skipped if this bound is at most 515. The other prune rejects a partial vertex that cannot reach degree three with the remaining labels. Neither rule assumes that the conjecture holds at a new pair.

**Exhaust the rest.** Run all 128 disjoint `geng` residue classes. On every remaining eligible graph with $a>515$, enumerate all independent deletions and remove only pairs already certified. The union left 18,393 distinct pairs. For every one, find a concrete smaller or reducible realization. The lift search appends independent twins on an independent neighborhood, or adds one vertex on that neighborhood and a leaf on the new vertex. The final verifier rebuilds each witness, checks triangle-freeness, checks its deletion set, and counts independent sets directly without using the lift formula. The witnesses supplied for 10,309 pairs had order fourteen; those for the other 8,084 had order fifteen. These are witness sizes, **not** a proof of their minimum orders. On the direct unpruned control `0/1024`, 1,177,296 irreducible graphs left the same single uncovered pair as the pruned search.

## Replay

Use the complete `run13` shards from the [order-thirteen test](ramsey_replacement_bound.md), nauty 2.8.8 (`geng.c`, matching headers and library), a C/C++ compiler, and Python. Set `NAUTY_INC` to the include flags for `gtools.h` and `nauty/gtools.h`, `GENG_C` to the source of `geng.c`, and `NAUTY_LIB` to the 32-bit-word nauty W1 library (the build here used `libnautyW1.a`). Run from this checker directory:

```sh
set -euo pipefail
mkdir -p run15/ex
g++ -O3 -std=c++17 ramsey_replacement_shard.cpp -o scan15
g++ -O3 -std=c++17 ramsey_replacement_lift.cpp -o lift
for s in 0 4 7 11; do nauty-geng -tq 15 "$s/16384" | ./scan15 15 >run15/e$s; done
python3 ramsey_replacement_seed15.py run13 run15/e{0,4,7,11} >run15/cert
gcc -O3 -DWORDSIZE=32 -DMAXN=32 $NAUTY_INC -DOUTPROC=observe -DPRUNE=skip -DSUMMARY=finish -c "$GENG_C" -o zgeng.o
gcc -O3 -DWORDSIZE=32 -DMAXN=32 $NAUTY_INC ramsey_replacement_prune.c zgeng.o "$NAUTY_LIB" -lm -o targeted
export CERT=$PWD/run15/cert
for j in {0..127}; do ./targeted -ctd3q 15 "$j/128" >run15/ex/r$j; done
sort -u run15/ex/r{0..127} >run15/targets
(for n in {1..11}; do nauty-geng -tq "$n"; done) | ./lift run15/targets >run15/w1
python3 ramsey_replacement_fifteen.py run15
```

The 128 searches can run in parallel with distinct output files. No claim for order sixteen or for all orders follows.
