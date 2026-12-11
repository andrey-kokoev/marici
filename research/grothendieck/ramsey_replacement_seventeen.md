# First-appearance replacement at order seventeen

**Result.** No counterexample. For every independent deletion on a connected triangle-free graph of order seventeen, of minimum degree at least three and with distinct open neighborhoods, both counts occur together on a smaller graph or on a reducible graph of order seventeen. This includes the empty deletion. It is not a count of all new diagonal pairs.

**Positive certificates.** With the notation of the [order-sixteen argument](ramsey_replacement_sixteen.md), Mantel's bound gives $a\ge82$. For a nonempty deletion $P$, the loss bound gives $a-b\ge17$. The remaining $m$ vertices must support $17-m$ distinct independent neighborhoods of size at least three, so $m\ge5$. Counting these neighborhoods, all singletons, the empty set, and at least four independent pairs gives $b\ge22$. The empty deletion instead gives $b=a$.

Start with certified pairs through order sixteen and their disjoint-isolate extensions. Seek positive witnesses for the allowed range through $a=4000$ by appending twins or a leaf to a small core. Direct independent-set enumeration verified 2,367,986 supplementary witnesses; only $(3920,3903)$ remained uncovered in that range. This was not treated as an impossible pair. The complete range used for branch pruning stops at 3919.

**Exhaustive test.** Use all 128 `geng -ctd3` residues with the degree-deficit and maximum-degree extension bounds from the order-sixteen proof. Evaluate each surviving twin-free graph against the full positive certificate. The search returned 3,485 distinct pairs still needing witnesses, with $4184\le a\le4244$. For each we reconstructed a graph and deletion and counted both coordinates without using the lift formula. Witness orders were 14 (50 pairs), 15 (821), 16 (1,201), and 17 (1,413); all same-order witnesses are reducible. The orders listed are not minima.

**Independent structural check.** A hard graph with an independent twelve-set has only five other vertices. They cannot span an edge: that would leave at most nine allowed neighborhoods of size at least three, fewer than the twelve distinct ones required. Enumerating the choices of twelve among the sixteen neighborhoods, modulo permutations of the five labels, gives 42 eligible classes and 6,127 pairs. Subtracting the certificate gives exactly the same 3,485 pairs as the unrestricted pruned search. This checks the residual, not an assumption about every hard graph's structure.

## Replay

Use the preceding `run16/certfull` and `run16/targets`, `nauty-geng` 2.8.8, and the same `zgeng.o`, include flags and W1 library as for order sixteen. Run from the checker directory with assertions enabled. Residue ranges can be parallelized with separate output files. `seed17` writes the certified set and the outstanding coverage holes on each pass. `verify17` checks the reconstructed witnesses for triangle-freeness, valid deletion, both counts, and size or reducibility.

```sh
set -euo pipefail
export LC_ALL=C
mkdir -p run17/ex
g++ -O3 -std=c++17 ramsey_replacement_seed17.cpp -o seed17
g++ -O3 -std=c++17 ramsey_replacement_lift.cpp -o lift17
g++ -O3 -std=c++17 ramsey_replacement_verify17.cpp -o verify17
./seed17 run16 run17/c0 run17/h0 4000
(for n in {1..11}; do nauty-geng -tq "$n"; done) | ./lift17 run17/h0 17 >run17/w0
./seed17 run16 run17/c1 run17/h1 4000 run17/w0
nauty-geng -tq 12 | ./lift17 run17/h1 17 >run17/w1
./seed17 run16 run17/c2 run17/h2 4000 run17/w{0,1}
for j in {0..3}; do nauty-geng -tq 13 "$j/128" | ./lift17 run17/h2 17 >run17/z$j; done
awk '!seen[$1,$2]++' run17/z{0..3} >run17/w2
./seed17 run16 run17/c3 run17/h3 4000 run17/w{0,1,2}
for j in {4..19}; do nauty-geng -tq 13 "$j/128" | ./lift17 run17/h3 17 >run17/z$j; done
awk '!seen[$1,$2]++' run17/z{4..19} >run17/w3
./seed17 run16 run17/cert run17/h4 4000 run17/w{0,1,2,3}
awk 'NR==FNR{h[$1,$2];next}!(($1,$2) in h)' run17/h4 run17/h0 >run17/filled
./verify17 run17/filled run17/w{0,1,2,3}
gcc -O3 -DWORDSIZE=32 -DMAXN=32 -DORDER=17 $NAUTY_INC ramsey_replacement_prune.c zgeng.o "$NAUTY_LIB" -lm -o targeted17
export CERT=$PWD/run17/cert
for j in {0..127}; do ./targeted17 -ctd3 17 "$j/128" >run17/ex/r$j 2>run17/ex/log$j; done
sort -u run17/ex/r{0..127} >run17/targets
(for n in {1..12}; do nauty-geng -tq "$n"; done) | ./lift17 run17/targets 17 >run17/wlast
./verify17 run17/targets run17/wlast
python3 ramsey_replacement_cover5.py run17 17
```

Recorded SHA-256: `run17/cert` `d0eee4978022ffe03728c87e8fd76792ebbb1fc3723aedb6ca8d48e076f4113e`; `run17/targets` `28e834ddeecbab1c553c8c1d49bc211dbf6a21dfc89c8b2e2deb1964e305b75e`.
