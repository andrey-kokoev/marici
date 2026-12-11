# Certified odd parts first possible at cost three: a lower bound

Fix a=2^k. The cost is the minimum triangle-free witness order for (a,b) minus k. The first full rows of density 1/8 give 151 distinct odd parts that cannot occur at cost <=2. This is a lower bound on the eventual slope for cost three by the [fixed-cost theorem](ramsey_replacement_arbitrary_cost.md), not a complete classification.

For each k=1,...,10 take the full order-(k+3) catalogue, union all its shards, and subtract b already present with the *same* a at a smaller order. To count globally new odd parts, remove powers of two from each b, discard the 17 [lower-cost odd parts](ramsey_replacement_quarter_structure.md), and subtract the parts already seen in earlier cost-three rows. This uses the complete order-13 catalogue but not the hard-only order-14 data. The latter cannot exclude a smaller-k occurrence for further rows without additional checking.

| k | exact-cost-three b | distinct parts absent at all lower costs, this row | first seen here | cumulative |
|---:|---:|---:|---:|---:|
|1–5|0|0|0|0|
|6|13|11|11|11|
|7|57|41|30|41|
|8|141|80|39|80|
|9|255|106|26|106|
|10|418|151|45|151|

[One witness per odd part](ramsey_replacement_eighth_witnesses.txt). The row format is `q n b P adj[0] ... adj[n-1]`, decimal masks with vertex 0 at the low bit. The finder uses geng with `-tqd1` (triangle-free, minimum degree one, disconnected allowed). An isolated vertex at the first k for a genuinely new odd part could be removed while retaining that part and the cost bound, so no isolate is required. The independent auditor reconstructs every graph, tests symmetry, loops, triangles and the independent deletion mask, and counts both coordinates by listing independent sets. It checks distinctness and membership outside the complete set of lower-cost parts. Supplying the optional catalogue output directory also checks exact set equality by first k. The finder can stop early; coverage comes from the full catalogues, not from that positive search.

Replay from this directory with the saved `scan` catalogue files (s1 to s12 and run13/s0 to s31):

```
python3 ramsey_replacement_eighth_catalogue.py catalogue SMALL_DIR CACHE_DIR OUTPUT_DIR
python3 ramsey_replacement_eighth_catalogue.py audit ramsey_replacement_eighth_witnesses.txt OUTPUT_DIR
```

Without the catalogue files, omit OUTPUT_DIR from the audit to verify the positive lower bound independently. To regenerate the witnesses, compile `ramsey_replacement_eighth_witness.c` in place of the pruning callback with the existing 32-bit-word geng object and nauty W1 library. Run `WANTED=OUTPUT_DIR/q$n ./finder -tqd1 $n` for each n from 9 to 13 and combine the resulting rows. The other orders in this catalogue range have no requested odd parts. The existing long scans are not used by this test.
