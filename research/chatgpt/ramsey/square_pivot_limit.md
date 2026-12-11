# A neutral vertex that covers a square edge need not be a switch

Keep the same triangle-route prefix, let y miss 7 and hit 12, and fix a legal 23 as in `check_square_pivot_limit.py`. Test only forbidden cliques with at least two vertices in 0..14 (the old vertices). A switch here means a vertex at which a hit forces one fixed first four and a miss forces one fixed second five, both containing the new link.

The neutral vertices (miss both p and y) that hit both ends of a square edge are exactly 16,17,18,19. All four must be missed under the starting tests. This is not already a refutation: two trial rows miss all four and pass those tests. One hits exactly the first thirteen and fails only second fives. The other hits {7,8,9,10,11,12,15,20,21} and fails only first fours. Thus no single clique rejects even the miss branch at any of the four candidates.

In this prefix the allowed traces of the trial on 15..22 are exactly empty and {15,20,21}. All three members of the latter set are equivalent as link bits. Vertex 15 meets p. The other two are neutral but miss both 5 and 8. A hit at 20 forces hits at 10 and 21; these complete the first triangle 10,20,21 to a four. A miss at 20 forces misses at 13,17,18; these complete the second quartet 13,17,18,20 to a five. So the two-clique proof still works, but none of the neutral vertices covering a square edge yields it.

## Exact test on an arbitrary fixed legal 23

`check_trace_switches.py` computes all such late switches without any order-24 solution search. Fix a legal trial trace R on the old 15. For each later vertex j, put j in B if R and j hit a common old first edge. Put it in H if R and j miss a common old second triple. The trial must miss B and hit H. Connect later vertices j,k by a constraint if j misses k and the trial trace and both vertices miss the ends of some old second edge. The trial must hit j or k. This list exhausts the two-old-vertex tests: a first four with the trial has at most one more late vertex, and a second five with the trial has at most two more.

To test one sign at a proposed switch, add that vertex to B or H. If B contains both ends of a constraint, or B meets H, the trace is impossible. Otherwise the precise forced hits are H and the constraint-neighbors of B; the precise forced misses are B. Indeed all remaining vertices can be hit at once, and any single remaining vertex can instead be missed. Intersect these forced sets over the feasible old traces. Together with the old trace bits, the intersections give exactly the triangles or quartets common to every trial on that branch. The conditional proof applies to one specified 23, not to every way to build that 23. It does not select a primary write.

Run `python -B check_square_pivot_limit.py` to check the example. `check_quartet_alternatives.py` checks the earlier two-prefix examples by signed implications instead.
