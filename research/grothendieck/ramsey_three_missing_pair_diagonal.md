# The high diagonal separates the five three-missing-pair parents

Fix six independent named hubs and twelve independent outside labels. Their omission masks are twelve distinct pairs on the hubs, so the mask graph is K6 minus a three-edge graph M. The candidate restorations add a hub c, retained in the deletion, with one or two outside contacts. Use the unfiltered pair support, including empty deletion. This differs from the two-doubled-mask family.

**Lemma.** The occupied diagonal above 5498 determines M up to hub permutation. In particular 6388 occurs for just the two-edge path plus disjoint edge. 

**Proof.** Write d_i for the degree in the mask graph and W=Σ_i 2^{d_i}. The parent trace on the exact hub blades of grades zero, one, two, and higher is 4096+W+27+42 = 4165+W. The five patterns below exhaust three-edge simple graphs, adding isolated hubs to reach six. W≤120. With two outside contacts the additional trace is at most 1024 in the empty hub sector and at most i(P)−4096 across the other sectors. Thus a≤2i(P)−3072≤5498. No zero-outside move is legal since then c could join all twelve outside labels.

With one outside contact of mask ij, triangle exclusion permits only hubs i,j as additional contacts; minimum degree three requires both. Every such move is legal. The new support is independent, the child is connected, the twelve outside supports stay distinct, and hub incidences are distinct since each hub occurs in at least two distinct masks. The restored hub has degree three, all old vertices have degree at least four, and no old hub shares its outside neighborhood with an outside label. Match c to its outside contact and then the six old hubs to six distinct remaining labels: each old hub has at least six remaining outside neighbors. Thus the independent twelve-side is maximum.

Conditional on taking c, the empty old-hub blade contributes 2048. The singleton sum is W−2^{d_i}−2^{d_j}. Among the four remaining hubs, 13−d_i−d_j masks are present pairs (subtract the degrees from 12 and add the shared pair once). The six pair sectors therefore contribute 6+13−d_i−d_j. The four triples and the four-set contribute 5. Combining with the parent trace yields

```
a_ij = 6237 + 2W − (2^{d_i}+d_i) − (2^{d_j}+d_j).
```

| M (isolates implicit) | W | Distinct high diagonal totals |
|---|---:|---|
| Triangle | 120 | 6403, 6429 |
| Three-edge star | 116 | 6395, 6412, 6426, 6429 |
| Three-edge path | 112 | 6387, 6404, 6413, 6421, 6430 |
| Two-edge path + disjoint edge | 104 | 6388, 6397, 6405, 6414 |
| Three disjoint edges | 96 | 6389 |

Indeed their respective minimum high totals are already distinct. These are entire high diagonals, not just examples of moves, because all one-contact choices were accounted for and all two-contact moves lie below the cutoff. The [two-orbit pooling at 6388](ramsey_equal_total_distinct_restoration_orbits.md) concerns different moves of the same parent. This proof excludes a collision of parent observations within the five types, not against other families.
