# The ninth row: one old vertex can matter

Here “old” means 0..14, including p and y. Keep the exterior square hits and the old first-side trace of y. Miss 7. Two different statements apply.

**All order-24 candidates.** A test on a forbidden clique is old-anchored if the clique contains at least one old vertex. No matrix passes all old-anchored tests. To see what is new in this assertion, suppose a matrix passes them. If illegal, it must have a first four or a second five wholly in the nine new vertices. Name the members of that set first among the nine; within each of the two groups only order the old traces. With y--12 free, the two anchored systems have checked refutations (391,552 and 111,909 RUP additions respectively). Thus a matrix passing the anchored tests would have to be legal, contrary to the *previous* order-24 theorem. This reduces the necessary tests; it does not give an independent short proof of that theorem. At order 23 an explicit matrix passes all anchored tests but contains an all-new second five. Run `check_anchored_misses.py` with python-sat.

**A sharp local witness.** Requiring at least TWO old vertices per test is insufficient, even starting with a legal 23. For the explicit single-miss prefix in `check_three_edge_obstruction.py`, leave every link of vertex 23 open. Using just two-old-vertex tests, the signed implications refute hits at 13,16,21,22. Those four vertices miss one another. This forces a second five with 23. The one-old-vertex test is essential here: a complete proposed row passes every other clique test at 24.

The proposed row makes the obstruction visible without a solver. On the five vertices {13,16,21,22,23}, list the common first neighbors of each indicated old edge:

| old edge | vertices of the five meeting both ends |
|---|---|
| 1--4 | 13,16,21,23 |
| 1--11 | 16,21,22 |
| 2--6 | 13,22,23 |

Members of any one row must miss one another, or make a first four with its old edge. Every pair of the five occurs in some row. In particular 22 cannot hit any member of the independent four in the first row. The middle edge crosses the two old sides of p. The table explains the contradiction for these traces; the implication check is what excludes changing the ninth row. On the earlier order-23 first-side-cap controls the same two-old-vertex method forces a missed quartet with p for both signs at 12, but the quartet labels differ. The fixed-quartet conjecture for these two-old-vertex tests is false. See the counterexamples below.

**A link can fail in different classes.** `check_quartet_alternatives.py` gives a legal 23 for each sign at 12. For each prefix, start with only the tests that involve at least two of vertices 0..14. No fixed quartet is missed by every trial row. In fact an explicit trial passes *every* second-five test. It fails only first fours. A different trial hits exactly the original 13 vertices. This core is first-triangle-free, so the trial passes every first-four test. Its only misses in 0..14 are p and y, which meet. Thus no second five against this trial can have two old vertices. Both trials pass the starting tests; no single additional clique test can reject both.

Two additional tests suffice on each prefix. With x=23, keep all links of x open. When y hits 12, a hit at 16 forces hits at 7 and 15, giving the first four 7,15,16,x. A miss at 16 forces misses at p,17,20, giving the second five p,16,17,20,x. When y misses 12, a hit at 17 forces hits at 19 and 1, giving 1,17,19,x first; a miss forces misses at p,16,18, giving p,16,17,18,x second. The implications use only the starting tests. The pivot misses p and y and meets both ends of 5--9 in each example. The two prefixes are different: changing just the link to 12 is not asserted to transport the proof.

The lower bound of two is exact for these witnesses, not a universal upper bound. Run `python -B check_quartet_alternatives.py` for direct witness checks and the sign implications. `search_quartet_guard.py` constructs the discovery formula with separate alternative rows on one shared prefix; no search result is an input to the boundary writer.
