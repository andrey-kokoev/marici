# From the seven bound-five terminal cores to the degree-four start at bound six

**Result.** On 22 fixed labels, specify a root and the four labels of its neighbors. The remaining 17 labels carry one of the seven terminal triangle-free graphs of independence number five. Only **one** core shape works. On a fixed labeling of that shape there are 144 ordered support tuples, with a two-orientation, three-choice constructor. Across all labelings the prescribed start has **25,609,494,822,912,000** finishes. This is the degree-four contribution, not the whole 22-label cell.

## Factor the joint test before enumerating four choices

Write $S_i$ for the independent set in the core adjacent to arm $i$. The four arms are mutually nonadjacent. For an independent set $X$ in the core, an independent set without the root can take $X$ and all arms that miss it. Thus $|X|+\#\{i:X\cap S_i=\varnothing\}\le6$ is necessary and sufficient for all $X$. The root plus a core set has size at most six. Triangle exclusion is equivalent to independence of each $S_i$.

Equivalently:

* Every **pair** of supports must together hit all independent **five-sets**.
* Every **triple** of supports must together hit all independent **four-sets**.
* All **four** supports together must hit all independent **triples**.

No smaller core set can violate the bound. No single independent support meets every five-set on these terminal cores, so repeated supports fail the pair test. This last fact is needed to multiply unordered results by $4!$; it cannot be silently assumed on smaller cores.

Order the supports by mask. Make a graph joining pairs passing the first test; let $N_i$ be the set of later neighbors of $i$. Write $H_k(U)$ for the supports hitting every independent $k$-set disjoint from $U$. It is an intersection of bitsets indexed by core sets, not a list of four-tuples. For each ordered-index triangle $i<j<h$ for which $S_h\in H_4(S_i\cup S_j)$, the set of possible final indices is exactly

$$N_i\cap N_j\cap N_h\cap H_4(S_i\cup S_j)\cap H_4(S_i\cup S_h)\cap H_4(S_j\cup S_h)\cap H_3(S_i\cup S_j\cup S_h).$$

Sum these cardinalities and multiply by 24. To construct, choose an actual last set bit and assign the four different supports to the four named arms by a permutation. Each finish determines its supports uniquely from its edges. This avoids testing a Cartesian product of four support lists.

## Construction table

Core IDs use increasing edge count, then canonical adjacency masks. Exact masks are in the [packet](ramsey_bound_six_four_arms.json). The penultimate and last unordered counts distinguish the four-set tests from the final triple tests.

| Core | Edges | Independent supports | Compatible pairs | Four-cliques passing pair tests | Also pass all four-set tests | Also pass all triple tests | Named finishes per fixed core |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1 | 40 | 675 | 11,204 | 0 | 0 | 0 | 0 |
| B2 | 40 | 675 | 11,588 | 28 | 6 | 6 | 144 |
| B3 | 41 | 642 | 10,688 | 26 | 0 | 0 | 0 |
| B4 | 41 | 645 | 10,939 | 17 | 0 | 0 | 0 |
| B5 | 41 | 645 | 10,693 | 0 | 0 | 0 | 0 |
| B6 | 42 | 615 | 10,002 | 0 | 0 | 0 | 0 |
| B7 | 42 | 609 | 9,639 | 0 | 0 | 0 | 0 |

The final triple gate removes no additional tuples **on this slice**. The intermediate four-set gate matters: the pair test alone would falsely admit B3 and B4. Even B1 and B2 have the same numbers of edges, independent supports and maximum five-sets (90 each), yet only B2 works.

## Six finishes without a search

In the stored B2 labeling take the following three supports:

* $\{1,3,5,9,13\}$
* $\{3,4,7,10,14\}$
* $\{2,4,8,12,16\}$.

For the fourth take $\{1,2,6,11\}$ alone, or add **one** of 0 and 15. The two extra vertices are adjacent, so both cannot be used. These are exactly the independent supersets of that fourth base. Use either this frame or its image under the involution $(1\;3)(2\;4)(5\;7)(6\;8)(9\;10)(11\;12)(13\;14)(15\;16)$. The resulting six unordered tuples are distinct. The checker compares them with all survivors of the factorization. This gives $2\cdot3\cdot4!=144$ named finishes, without any symmetry division on a fixed labeling. B2 has $17!/2$ labelings. Therefore the count for the fixed root and fixed neighbor labels is $(17!/2)144$. For a fixed root with any four neighbors multiply by $\binom{21}{4}$, giving **153,272,826,515,128,320,000**. Neither number counts unrooted shapes.

## Independent destination check

The core masks were generated from the [previous exterior-only pentagon construction](ramsey_pentagon_transfer.md), not from 22-label deletions. The sum of their labeling counts recovers the full 17-label mass. Only after constructing the predictions does the checker read the 191-shape 22-label catalogue. For each child $C$ let $r_B(C)$ count degree-four roots whose nonneighbors induce $B$. The catalogue gives $4!r_B(C)|\mathrm{Aut}(B)|/|\mathrm{Aut}(C)|$ ordered tuples over a fixed labeling of $B$. These counts agree **for every core and child**, not just in total. Three child shapes have a degree-four root: one has one such root and two have two each. The other 188 do not participate in this row.

**Replay:** `python research/grothendieck/ramsey_bound_six_four_arms.py`. It recomputes from the seven stored masks, checks the explicit constructor, materializes each surviving tuple, checks triangle exclusion and the exact independence number, compares with the catalogue, and verifies the saved packet. To check the origin of the seven masks as well, retain the order-17 worker output from `ramsey_bound_five_replay.sh` and pass `--generated-exteriors PATH`. [Checker](ramsey_bound_six_four_arms.py).

**Open:** The full fixed-root total also needs degrees five and six, with 16- and 15-label cores. The missed-set criterion transfers, but this seven-row calculation does not give their counts or establish that the same small frame suffices.
