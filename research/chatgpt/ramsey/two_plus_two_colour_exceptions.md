# Two hits at p and two at y: separate the two failure classes

Use the single-miss order-15 frame: y misses 7 and hits 12. Of the eight additions, two hit y, two hit p, and four miss both. The p and y groups are disjoint (the old edge p--y already has four common hits). Name the groups 15..16, 17..18, 19..22 in that order. Within each group, sort the first-contact bits on 0..12 in increasing lexicographic order, with a miss before a hit. Counts below refer to matrices with these names, not an unlabeled graph census.

Start a trial for x=23 with all clique tests containing at least two old vertices (0..14). There are two useful restrictions of this trial set:

* Among trials **passing all second-five tests**, a single first-four test rejects every such row, except on two matrices. On both exceptions the exact unrestricted minimum is three: two first tests and one second test.
* Among trials **passing all first-four tests**, a single second-five test rejects every such row, except on four different matrices. On each of these four matrices two second tests alone reject every starting trial, and neither can be replaced by a single test.

The first statement is vacuous if there are no trials passing every second test. For the second restriction there is always at least the row that hits exactly 0..12. The statements concern all legal 23-prefixes with these side counts, not a sample of possible old traces.

## Why the first pair needs three tests without a saturated missed triple

The two matrices differ only at 9--20. In both matrices x must miss p and 21. The vertices p,15,16,21 miss one another. To avoid their second five, x must hit 15 or 16. A hit at 15 forces hits at 12 and 20, completing the first four 12,15,20,x. A hit at 16 forces hits at 1 and 19, completing 1,16,19,x. Each sign implication uses only the starting tests.

Conversely, two explicit trials fail only first fours and their failure sets are disjoint. In fact one fails only 12,15,20,x; this test is compulsory. The core trial fails only second fives. No pair of tests can reject all three trials. Any forced miss lies in {p,y,17,18,21,22}, since each vertex outside this set is hit by at least one of the three trials. Every pairwise-missing triple inside the set has at most two common misses. Thus the three-test proof is not an application of the saturated-triple result.

## Proof of completeness

For the first restriction, use one shared legal host and a separate trial row for each i in 0..22. Each trial passes every second test and the starting tests. For each first triangle T, require that some i in T misses x in its own row. Such witnesses exist exactly when no triangle is hit in every trial. Exclude both displayed exception matrices with one clause that omits 9--20. The resulting formula is unsatisfiable (88,442 clauses; 862,561 DRAT steps checked).

For the second restriction interchange hits and misses and require trials to pass every first test. To refute a common second five it suffices to witness hits at 13..22: the core trial hits every quartet intersecting 0..12. Exclude the four listed matrices. This formula is also unsatisfiable (39,084 clauses; 788,110 DRAT steps checked). Direct checks establish that the six excluded matrices are distinct, legal, correctly named, and actual exceptions. For the four second-class exceptions the full starting trial sets have sizes 43, 33, 33, and 32.

Use `python -B check_colour_exceptions.py` for the direct checks in this directory. To reproduce both proofs, run `uv run --offline --no-project --with python-sat python -B check_colour_exceptions.py first second` with the repository's release build of `drat-checker` available.

A four-test lower bound in the 2+2 case cannot be established by trials failing in only one class: on the six exceptions at most three tests already suffice, and everywhere else two tests cover the two restricted families. This does **not** say those two tests reject mixed-failure trials. A search for a genuine four-test host here must retain mixed failures.
