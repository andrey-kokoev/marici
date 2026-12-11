# The order-19 bipartite 6+13 family passes the replacement test

Scope: either side of a triangle-free bipartite graph is specified as an independent set, with side sizes six and thirteen. A disconnected graph, a graph with a vertex of degree below three, or a graph with repeated open neighborhoods already admits a reduction. The search treats the remaining (hard) graphs. It includes empty deletions. Relative to the unchanged production certificate `run19/b5` (SHA-256 `1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68`), exactly two distinct pairs survive. Both have strictly smaller (order-18) replacements. No minimum order is claimed. Pairs already certified by b5 need not have a strictly smaller witness.

## Why the search is exhaustive

Let O be the 13-side. Each of its vertices has a distinct neighborhood of size at least three on the six-side, so its *nonneighbor* mask is one of the 42 six-bit masks of weight at most three. Choose thirteen. For two six-side vertices, at most five of the chosen outside vertices avoid both (types of size at least three on the other four). Their degrees thus sum to at least eight. This gives singleton cover contributions at most 3,072: all degrees are at least four, or one degree is three and all the others are at least five. The analogous upper bounds for nonempty cover subsets of sizes two, three, and at least four give

a <= 8192 + 3072 + 15*32 + 20*2 + 22 = 11806.

A deletion meeting O loses at least 4,096 independent sets, so b<=7,710. All hard-graph pairs in this range are already certified: the scanner checks the b5 header/limit and that its smallest missing b is 8,031. A deletion disjoint from O leaves b>=8,192. The resulting box contains 4,623 b5 holes.

For all remaining deletions use six-bit retained cover masks R. If z[T] counts outside types containing T as a subset of their nonneighbor masks, the independent-set count after deletion is sum_{T subset R} 2^z[T]. Taking R=63 gives a. The [scanner](ramsey_replacement_six13.cpp) groups the chosen triples under all permutations of the six cover labels, then tries every choice of pairs, singletons and the empty type. Permuting labels preserves the entire deletion spectrum. Before any degree or row rejection, the sum of the numbers of completions times the sizes of their triple orbits is checked against C(42,13)=25,518,731,280. There are 1,966 triple orbits of the allowed sizes. At a possible hit it checks that the six inside neighborhoods are distinct. Connectivity follows from the other tests: two separate components would each need three of the six vertices, then each component permits only one outside type. Cross-side twins are impossible at positive degree.

## Positive certificates first, then source feasibility

The existing `run19/cv4` list audits to 107 distinct smaller witnesses. Extending the small-cover lookup to the whole box supplied order-18 witnesses for 3,676 distinct candidates in total. The search on the other 947 found no hard source. A second pass, without skipping any of the 4,623, returned only (9014,8445) and (9138,8597). Both already occur among the 107. The independent auditor rebuilds the actual 19- and 18-vertex adjacency lists, checks triangles and marked deletions, and uses the vertex-deletion recurrence for both counts. The full order-19 residual must therefore include at least 2,059 pairs: these two and the disjoint [set of five-cover predictions](ramsey_replacement_cover5_order19.md). The full scan was neither used nor changed.

## Replay

From this directory in WSL/Linux, with assertions enabled:

```bash
cert=$HOME/.cache/ramsey-nauty/run19/b5
g++ -std=c++17 -O3 ramsey_replacement_six13.cpp -o /tmp/six13
/tmp/six13 "$cert" --all >/tmp/six13.sources
cmp /tmp/six13.sources ramsey_replacement_six13_sources.txt
python3 ramsey_replacement_six13_audit.py ramsey_replacement_six13_smaller.txt /tmp/six13.sources
```

The stored [hard graphs](ramsey_replacement_six13_sources.txt) and [smaller witnesses](ramsey_replacement_six13_smaller.txt) alone suffice for the two positive checks. For the optional 3,676-witness prepass, extract the pairs satisfying `8192<=b<=a<=11806` from `bulk holes b5`, run `covers 19 11806 4 13` on those pairs, and supply the output to the auditor. Full enumeration with `--all` does not depend on that prepass.
