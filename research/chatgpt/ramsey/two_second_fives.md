# A ninth row need not fail in opposite classes

Let `p=13`, `y=14`, and `x=23`. Start with a legal 23. A trial is a row for x that passes each clique test with at least two vertices in 0..14. A pivot here means a link whose two signs force a particular first four on a hit and a particular second five on a miss. The assertions below concern clique tests, not the selection of new links.

## Counterexample when y misses 7 and hits 12

`check_no_late_pivot.py` gives a prefix with three hits at y and one at p. Two rows pass all the starting tests **and every first-four test**. The two rows have no second-five failure in common. Thus no single test suffices. No link to x can be a pivot: if either row hits its vertex, that row defeats the hit branch. If neither hits it, their disjoint failures defeat the miss branch. This argument also rules out pivots among 0..14.

There is still a short proof. The independent quartets are Q={p,15,17,20} and S={y,19,21,22}. The starting tests force misses at p,15,20 and at y,21,22. To meet both quartets, x must hit both 17 and 19. A hit at 17 requires a hit at 4. A hit at 19 requires a miss at 4. Hence x misses Q or S. The checker establishes these implications without fixing a trial row or using SAT. Exactly two extra clique tests are necessary and sufficient on this prefix.

## Bound with three hits at y

Keep the square links, let y miss 7, and leave the link to 12 free. For **each** legal 23 in which three of the eight added vertices hit y, at most two extra clique tests suffice. The tests may depend on the prefix. The three hits can be named as in `y_frame()` by the [diagonal count](exterior_diagonal_count.md). The remaining five miss y. At most two hit p: in the single-miss case use the order-22 joint cap, and in the double-miss case use the two-hit bound at p. Other than this frame and side count the eight rows are not fixed.

`check_three_y_two_tests.py` refutes a counterexample in each branch. In `search_free_quartet.formula`, ten separate trial rows record the possible hits at vertices 13..22, all on the same host. The trial that hits exactly 0..12 meets every quartet that intersects 0..12. Thus, to exclude a fixed quartet, every independent quartet in 13..22 must have at least one vertex that some trial hits. Each of the ten rows can witness a hit at its own vertex; these are alternatives, not ten vertices simultaneously appended to the prefix. For each proposed pair of extra tests, a counterexample needs one trial avoiding both tests if both cliques are present. This condition is sufficient to check a short explicit list of pairs; the list need not enumerate every possible pair. Rows with the same side count are ordered on 0..12 only inside each interchangeable group.

| y hits 12 | number hitting p | conclusion | checked RUP additions |
|---|---:|---|---:|
| yes | 0 | fixed quartet or opposite-class pivot | 15,282 |
| yes | 1 | fixed quartet or a pair of tests | 40,104 |
| no | 0 | fixed quartet | 51,792 |
| no | 1 | fixed quartet or opposite-class pivot | 97,127 |
| either | 2 | fixed quartet containing p or y | 39,194 |

Run `python -B check_no_late_pivot.py` for the direct lower bound. Run `uv run --offline --no-project --with python-sat python -B check_three_y_two_tests.py` to generate and check the five refutations. The proof does not extend this two-test bound to prefixes with fewer than three hits at y.
