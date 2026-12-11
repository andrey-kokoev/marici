# Five common misses: no fourth test

Keep the single-miss frame (y misses 7, hits 12 and the exterior square). Start with a legal 23, and leave x=23 free. The starting tests have at least two vertices from 0..14. The table counts additional individual first-four or second-five tests on one host. Different hosts can need different tests. The p and y hit sets among the eight additions are disjoint.

| Hits at y | Hits at p | Common misses | Verified upper bound |
|---:|---:|---:|---:|
| 2 | 1 | 5 | 2 |
| 1 | 2 | 5 | 3; all but eight named matrices need at most 2 |
| 2 | 0 | 6 | 2 |
| 1 | 0 | 7 | 2 |

Together with the [three-hit](three_clique_tests.md) and [two-plus-two](two_two_minimum.md) results, this rules out four tests for **every** legal 23 with exactly five common misses. The exact eight-matrix count concerns the 1-at-y, 2-at-p case, not the previously settled three-hit cases.

## The eight sharp prefixes

Name the y-hit 15, the p-hits 16 and 17, and the common misses 18..22. Within each group sort by the binary trace on 0..12 in increasing lexicographic order, miss before hit. In `check_five_neutral_exceptions.py` the eight matrices are two families, each with two independent free links:

* In the first family the free links are 0--15 and 16--22.
* In the second family they are 2--15 and 18--20.

In **both** families all starting trials miss the same independent triple S={y,17,22}. In the first family its common misses are {2,18,20}; in the second they are {1,16,20}. These are first triangles. In each case the second five made by missing the old member of the triangle already belongs to the starting tests (it contains that member and y). A miss at either of the two other members gives an additional second five with S. Two hits give a first four with the old member. This proves sufficiency of three. For necessity the checker enumerates the starting trials by their old traces. Take a trial with the fewest failures. For every test rejecting it, the remaining trials have no failure in common. Thus two tests cannot suffice. This verifies an actual minimum on each of the eight legal hosts, not just three tests found by the search.

## Exhaustion

For two hits at y, use the old traces and mutual link of those two vertices as in the 2+2 proof. The 212 possibilities need not each have an order-23 continuation. For one hit at y there are 41 legal old traces. The remaining host links stay free within each case, except for the stated side counts and the ordering convention. The `formula` in `search_free_quartet.py` requires that no fixed quartet is missed (the core trial already hits all quartets meeting 0..12). For a counterexample, each proposed cover must admit one starting trial avoiding all its tests when the corresponding cliques exist. The separate trials share the host but are not joined. `blocker` encodes this requirement; a checked refutation proves that the listed choices suffice. Discovery is not an input to the proof other than the proposed menus.

* Two y-hits: the global DRAT proofs for zero and one p-hit checked 694,341 and 1,284,674 steps. The retained sector proofs checked 135,556 and 1,316,329 RUP additions. All covers used at most two tests.
* One y-hit, two p-hits: the 41 sector proofs checked 5,035,414 RUP additions. Only sectors 25,26,33,37 used three-test menu entries. In each, exclude just the two explicitly checked matrices for that sector, retain only two-test entries, and refute a counterexample again. The four refinements checked 566,000 additions. `check_five_neutral_exceptions.py --proof` reproduces them.
* One y-hit, zero p-hits: all 41 sectors were checked, with at most two tests. The runs used 6,193,348 RUP additions in total. To reproduce this count use `--split` on sectors 4,30,31,33,34,35,37,38,39,40; use the ordinary proof on the others. The split only names the number of hits at 0 among the lexicographically sorted neutrals.

From this directory use `uv run --offline --no-project --with python-sat python -B` followed by the following script and arguments:

```
check_two_y_sparse.py 0 global        # also run with 1
check_two_y_sparse.py 0 branches      # also run with 1
check_one_y_menus.py 2
check_five_neutral_exceptions.py --proof
check_one_y_menus.py 0                # optional --split, and/or a list of sectors
```

The global checks use the repository release build of `drat-checker`. `one_y_1_p_menus.json` is additional **candidate** proof data for the one-plus-one case. All 41 discovery runs finished, but not all of its independent refutations have been replayed. It is not used in the table. In particular, this work does not prove a universal three-test bound.
