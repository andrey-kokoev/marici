# Frozen order-19 prediction from a five-vertex cover

**Prediction:** the full `run19/b5` scan will return exactly the [2,057 listed pairs](ramsey_replacement_cover5_order19_prediction.txt). The list was generated before looking at the partial shard outputs in this experiment. SHA-256 `78cfd49fd8f7d038a17b127c1fa67758c8eddf25ddc8ac25f91c57c957eea32f`; seed SHA-256 `1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68`. No production seed or worker was changed. The five-cover pairs certainly occur and all seven first coordinates exceed the certificate file limit of 14,000. The conjectural direction is that no *other* pair occurs outside the certificate. At the first comparison 26/128 completed shards had emitted no targets. This neither confirms nor refutes equality.

**Subsequent test: the equality prediction is false.** The [six-cover feasibility test](ramsey_replacement_six13.cpp) found (9014,8445) on a connected, twin-free 6+13 bipartite graph of minimum degree three. Deleting a single cover vertex realizes the second coordinate. A matching saturating the six-side rules out any five-cover. The [independent verifier](ramsey_replacement_six13_verify.py) checks all of these facts, the frozen-list exclusion, and the actual set bit in `run19/b5`. It also reconstructs an 18-vertex witness from the earlier `run19/cv4` record and counts both coordinates directly. Thus the full mathematical residual contains at least 2,058 pairs, including this one; the replacement conjecture survives this example. This search stopped on its first hit and did not count all six-cover residual pairs. Replay `python3 ramsey_replacement_six13_verify.py ~/.cache/ramsey-nauty/run19/b5`. The original prediction file remains unchanged.

**Why just seven cases?** Fourteen independent vertices in a hard order-19 graph need fourteen distinct neighborhoods of size at least three among the remaining five vertices. An edge on the five side forbids seven of the sixteen possible types. Hence the cover is edgeless and precisely two types U,V are omitted. All choices leave a connected graph of minimum degree at least three with no repeated neighborhoods: initially each cover vertex has degree eleven, and two different cover vertices differ on eight outside types (four in each direction). Removing two types cannot destroy either property. Relabelling the five cover vertices identifies exactly the choices with the same unordered sizes and intersection size. The sides have distinct vertex counts, and the graph is connected bipartite, so these are the graph isomorphism classes too.

| Omitted type sizes and intersection size | i(G) | Distinct b |
|---|---:|---:|
|3,3,1|16514|303|
|3,3,2|16522|355|
|3,4,2|16531|321|
|3,4,3|16539|327|
|3,5,3|16547|253|
|4,4,3|16548|275|
|4,5,4|16564|223|

**Checks and replay.** `ramsey_replacement_cover5.py` enumerates with a rank recurrence. Independently, `python ramsey_replacement_cover5_order19_check.py` derives all seven rows by summing over the cover part of each independent set and confirms exact equality with the frozen file. The [witness certificate](ramsey_replacement_cover5_order19_witnesses.txt) supplies replacements for *every* predicted pair (SHA-256 `db7aa720919470fa407f9f9accef1de88613388e831c3cf3e0e2f49233976a47`). A sparse twin/leaf search on bases through order 11 found 2,043; bases of order 12 supplied the last 14. The independent graph reconstructor checked 43 witnesses of order 16, 306 of order 17, 688 of order 18, and 1,020 reducible witnesses of order 19. Orders supplied are not lower bounds. From this directory:

```
g++ -std=c++17 -O3 ramsey_replacement_verify17.cpp -o audit
WITNESS_ORDER=19 ./audit ramsey_replacement_cover5_order19_prediction.txt ramsey_replacement_cover5_order19_witnesses.txt
```

After the full scan, `python3 ramsey_replacement_cover5.py ~/.cache/ramsey-nauty/full-watch-19 19 ~/.cache/ramsey-nauty/run19/b5` compares sets, not row counts. A proper superset refutes this prediction, not the replacement conjecture; a missing predicted pair indicates a verification discrepancy.

**A partial exclusion beyond the five-cover family.** Suppose a hard graph has an independent 13-set O and its six-vertex complement C is also edgeless. For two vertices of C, at most five outside types can avoid both (choose at least three from four). Thus their degrees sum to at least eight. If one has degree three then the other five have degree at least five; otherwise all six have degree at least four. The singleton cover contributions to i(G) therefore sum to at most 3,072. Each two-element cover part contributes at most 2^5, each triple at most 2, and each larger set only 1. Therefore a≤8192+3072+15·32+20·2+22=11,806. If an independent deletion meets O, at least 4,096 subsets of O disappear, hence b≤7,710. The smallest second coordinate of any set bit in the whole b5 table is 8,031 and a is within its 14,000 limit. Such a deletion **cannot add a residual pair**. This does not cover deletions confined to C, six-covers with internal edges, or graphs with smaller independent sets.
