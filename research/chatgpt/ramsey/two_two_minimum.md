# Exact three-test boundary with two hits at each of p and y

Keep the order-15 frame: y misses 7 and hits 12. In a legal 23, name the two additions meeting y first (15,16), the two meeting p next (17,18), and the four common misses last. Within each group sort by the bits on 0..12, miss before hit. A trial for x passes all clique tests with at least two vertices in 0..14. The count below is of additional tests, on a specified host; their choice can depend on the host.

**Every such host needs at most three tests. Exactly four named matrices need three.** Start with `check_split_first.host()`. Assign either sign independently to 9--20 and 18--22. Leave every other link unchanged. These are all four matrices. The free link 18--22 does not change the old traces used for naming. In all four matrices the starting tests force x to miss p and 21. The quartet p,15,16,21 is pairwise missing. A hit at 15 forces hits at 12 and 20. A hit at 16 forces hits at 1 and 19. Thus the same three tests work:

1. p,15,16,21,x second;
2. 12,15,20,x first;
3. 1,16,19,x first.

Conversely three trial rows have disjoint failure sets on each host. With 18--22 first, their failure counts are 2,1,14. With 18--22 second they are 2,2,16. In this latter case the middle trial fails in both classes. The two failures are the first four 12,15,20,x and the second five 10,16,18,22,x. This is the mixed case not decided by counting first-only or second-only failures. All four minima are checked without trusting any host supplied by a SAT model.

## Exhaustion of the other prefixes

1. Split on the traces of 15 and 16 on 0..14 and their mutual link. There are 212 named, legal possibilities up to order 17. To make a counterexample to a single fixed quartet, use one shared host and ten separate trial rows. A quartet in 13..22 must have a feasible hit on at least one of its vertices. Row i can witness the hit at i. All other quartets are hit by the trial that hits exactly 0..12. Excluding 21 listed cases makes this formula unsatisfiable (34,881 clauses, 771,835 DRAT steps). This covers all other assignments, without requiring enumeration of their order-23 completions.
2. In each of the 21 cases, leave every unspecified host link free. The stored menus contain 77 pairs of tests in total. For a counterexample to a pair, if the indicated triangle(s) or quartet(s) exist on the host, one trial row must avoid **both** tests. Add a separate such row for each menu entry. All rows refer to the same host, not to one another. In case 134 exclude the four directly checked matrices using one clause that omits the two variable links. All 21 counterexample formulas have checked RUP refutations (246,119 additions total).

## Keeping the two common tests from the colour restriction

Outside the six earlier [colour exceptions](two_plus_two_colour_exceptions.md), a first-four test can reject every trial passing all second tests, and a second-five test can reject every trial passing all first tests. **The two common tests can be chosen so that at most one further test suffices.** This additional statement is about a choice, not every choice.

A cover with tests in opposite classes already does the job. A fixed second five does too. For a cover with two second fives, there are no trials passing all second tests. It suffices to find a two-test cover in which the designated second test rejects every trial passing all first tests. Six menus needed this check. To refute a directed pair of second tests Q,T one must either avoid both on a trial, or avoid Q on a trial passing every first test. A selector enforces this disjunction. Exclude the four known matrices on which no such common second test exists. The six refined refutations checked 67,220 RUP additions. For the two remaining three-test matrices (18--22 second), direct trial enumeration checks the common tests 1,16,19,x and p,15,16,21,x, and the extra test 12,15,20,x.

Reproduce in this directory with python-sat and the release build of `drat-checker`:

```
uv run --offline --no-project --with python-sat python -B check_two_two_minimum.py --proof
uv run --offline --no-project --with python-sat python -B check_mixed_row_choice.py
```

`two_two_cover_menus.json` is a list of candidate pairs, not a trusted classification. `--generate` repeats their discovery; it is unnecessary for checking the proof. Together with the earlier three-hit bounds at p and at y, this leaves only prefixes with **at least five of the eight additions missing both p and y** as possible four-test examples. It does not settle those cases or prescribe a construction step.
