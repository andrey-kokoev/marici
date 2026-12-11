# Order 19: the replacement conjecture holds when alpha is at least thirteen

Relative to the unchanged run19/b5 certificate (SHA-256 `1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68`), the complete residual in this family consists of 2,059 distinct positive pairs. All have verified smaller or same-order reducible witnesses. This does not bound the residual from graphs with independence number at most twelve. The result is relative to the same positive certificate as the full order-19 run; it does not assert that all pairs have strictly smaller witnesses.

## Scope split

Graphs already admitting a reduction need no search. In a hard graph, any independent set must use distinct neighborhoods of size at least three on its complement. An independent set of size 15 is impossible: a four-vertex complement permits just five types. At alpha=14 the [five-cover proof](ramsey_replacement_cover5_order19.md) gives exactly 2,057 residual pairs. At alpha=13 choose any independent 13-set O and write C for its six-vertex complement. If C is edgeless the [6+13 bipartite scan](ramsey_replacement_six13.md) returns exactly two pairs, (9014,8445) and (9138,8597). Both have an independent-set count below 2^14, hence have alpha=13 in those sources. What remained was the case with at least one internal edge in C.

## Six-vertex complement with edges

Generate all nonempty edge masks on the six labelled vertices, group by permutations of the six labels, and reject triangles. For each remaining internal graph H, the outside types are its independent subsets of size at least three. Seven isomorphism classes admit at least thirteen types. Choose 13 distinct types in each class, without requiring a unique choice of O per graph. Duplicate sources do not affect the union. Counts below precede rejection by degree, twins or alpha. Edge masks index (u,v) in increasing v and then increasing u, starting at (0,1).

| Representative edge mask | Available types | Choices |
|---:|---:|---:|
|1|27|20,058,300|
|3|20|77,520|
|11|17|2,380|
|12|16|560|
|13|13|1|
|75|16|560|
|1099|16|560|

The scan checked each count against the binomial coefficient, for a total of 20,139,881 choices. If T is independent inside C, let Z(T) be the set of outside vertices avoiding T. Then alpha=max_T(|T|+|Z(T)|); skip alpha>13, which has already been treated. Reject inside degrees below three and equal open neighborhoods. A cover vertex with no outside neighbors would extend O, contradicting alpha=13. Thus no cross-side twins exist. In a disconnected hard graph with every cover vertex meeting O, each component would use at least three cover vertices; two such components allow at most two outside types in total, not thirteen. These tests cover precisely the structural assumptions needed here.

## Deletions and output

For a deletion D inside C and P inside O, D must be independent and P must be contained in Z(D). For each such choice the count is

    b(D,P) = sum over independent T in C disjoint from D of 2^|Z(T) minus P|.

In particular a=b(empty,empty). No upper bound or lower bound specific to the edgeless six-cover was imported. Rows above the certificate limit would be checked in full. In fact the largest observed a after the structural tests was 12,594, below 14,000. The row's actual smallest uncertified b is used as a safe lower threshold. A nonempty P removes at least 8192−2^(13−|P|) subsets from O alone, even after D is deleted. Thus b(D,P)≤b(D,empty)−8192+2^(13−|P|). For this certificate every outside-containing deletion was either inadmissible or excluded by a certified bound. Of all remaining inside deletions, the only distinct residual was **(9014,8445)**. It was already present in the bipartite case and already has a verified 18-vertex witness. The independent verifier checked the actual graph, alpha, independent deletion, both coordinates, the seed bit, and the smaller witness. No additional production target is implied beyond the known 2,059.

## Replay

From this directory, under WSL/Linux, with assertions enabled:

```bash
cert=$HOME/.cache/ramsey-nauty/run19/b5
g++ -O3 -std=c++17 ramsey_replacement_inside6.cpp -o /tmp/order19-inside6
/tmp/order19-inside6 "$cert" >/tmp/order19-inside6.sources
cmp /tmp/order19-inside6.sources ramsey_replacement_inside6_sources.txt
python3 ramsey_replacement_inside6_verify.py "$cert"
```
