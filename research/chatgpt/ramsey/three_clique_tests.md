# Three extra clique tests can be necessary

Keep the order-15 frame. Let y miss 7 and hit 12 and all four vertices of the square. Let x=23. The starting tests are all clique tests with at least two vertices in 0..14. Count a test by its actual vertex set and class. A pair of cases or a derived implication is not a single clique test.

## Lower bound

In `check_three_necessary.py`, only 15 hits y and only 16,17 hit p. The prefix is legal at 23. Three different trial rows on this **same** prefix pass the starting tests. The checker inserts one row at a time and lists every failure at 24.

| Trial | Hits on 15..22 | Failed first fours | Failed second fives |
|---|---|---:|---:|
| A | 18,21 | 0 | 4 |
| B | 20 | 0 | 13 |
| C | 18,20,21 | 4 | 0 |

A and B have no missed quartet in common: their common misses are 5,13,14,15,16,17,19,22, which do not contain four pairwise misses. C fails no second-five test. Thus no clique test rejects two of these three rows. The optional `search_disjoint_trials.py` searches for exactly this condition. Its solver is not needed for the check.

## Upper bound on the same prefix

The forced misses include S={y,17,22}. This step does not use any link between late vertices. For each admissible old trace of x, take a late vertex v in {15,16,17,19,21,22}. If x and v hit an old first edge, x must miss v. If both miss an old second triple, x must hit v. Discard the trace if both conditions hold at any v. Each of the 962 surviving traces misses y and forces misses at 17 and 22. The traces of 18 and 20 are not inputs to this calculation.

S consists of pairwise misses. Its common misses are 2,18,20. They form a first triangle: in any legal 23, two common misses of an independent triple must meet or give a second five. Therefore a row that misses S must either miss one of 2,18,20 and make a second five, or hit the entire triangle and make a first four. The test for a miss at 2 already belongs to the starting tests (2 and y are old). The remaining three are precisely the tests needed. This argument also applies on any legal prefix with those six old traces and the indicated links on S and the triangle; the lower bound is checked on the explicit prefix only.

## Contrast: three hits at p

The two-test bound still holds if three additions hit p. With y missing 7 and hitting 12, the paired-cap bound permits at most two hits at y at order 23. With one or two hits at y, there is a fixed missed quartet containing p or y. With no hit at y, there is either such a quartet or a pivot at 15 (the first of the three p-hits in increasing lexicographic order of their old thirteen contacts). In the pivot case the first triangle is 7,15,16 and the second quartet contains y and 15. `check_three_p_two_tests.py` uses the same alternative-row certificate as `check_three_y_two_tests.py`. It checked 75,370, 50,060 and 10,610 RUP additions for zero, one and two hits at y, respectively. No branch forces the other eight rows by assumption. When y also misses 12, three p-hits are impossible already by the first-side bound.

Run `python -B check_three_necessary.py` for the sharp example and `uv run --offline --no-project --with python-sat python -B check_three_p_two_tests.py` for the p-cap certificates. The example disproves a universal two-test bound; it does not establish a universal three-test bound.
