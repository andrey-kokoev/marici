# Recovery from permitted and rejected constructions

Fix labels, rule and a legal reference G. Unknowns are the edge colors of H.
Each demand of a plan p specifies a color c, an old order s and a region P.
Expand it into the tests (c,S) for all s-subsets S of P. Write D(p) for
these tests and q(c,S) for the conjunction that every edge of S has color c
in H. The empty conjunction is true. Include the empty plan.

* Positive constraints: for each p permitted by G, require NOT q(c,S) for
  every member of D(p). This is precisely avoidance of exposed absences.
* Negative constraints: for each p rejected by G, require the disjunction
  of q(c,S) over D(p). Do not require the same reason as in G.

[SignedRecovery.agda](SignedRecovery.agda) proves the constructive test:
`decide` produces acceptance or an actual old clique with its demand;
`preserve`, `explain` and `exact` give both directions of the signed criterion.
The following reductions and examples are mathematical deductions.

## Reduce the negative constraints

Delete new sites, retaining the old labels and all remaining contacts.
A rejected plan contains a rejection minimal under these deletions. It
suffices to block the minimal ones: a violation persists under extension.
Their proper restrictions pass on G, so the positive constraints ensure
that they pass on H too. Consequently **every** violation in H on a minimal
rejection uses all new sites. Otherwise delete an unused site.

For at least two new sites they therefore form a monochromatic clique of
a fixed color c. Only one old region matters: the old sites with color c
to every new site. It must contain a c clique of order r_c minus the number
of new sites. For one new site retain the disjunction over both colors.
The minimal rejections are the minimal nonfaces of the complex of legal
restrictions to new sites, for each fixed contact pattern. They are not
minimal forbidden sets of coordinate flips in one incoming row.

## Exact edge criterion

Constrain one edge to the opposite of its reference color. If the positive
constraints become inconsistent, the edge follows from permitted plans.
A directly exposed opposite pair is a special case. If the positive system
still has a model but the signed system does not, rejection information is
necessary. Otherwise an alternative state has exactly the same futures.
This uses a finite labeled edge domain. No claim of efficient solving follows.
The complete E table already specifies rejections: a plan passes iff all
its demands are exposed. Merely avoiding the entries of E is weaker than
requiring the candidate to reproduce E exactly.

## One example separating the implications

Use [3,4], sites 0 through 4, and Y edges 03,04,12. Write a row by its Y set.
The passing rows are 3,4,13,14,23,24,34,134,234 (check independent Y sets
whose complement contains no N triangle). They force 13,14,23,24,34 to N.
The N-linked rows 14 and 24 have common N set 03; their acceptance forces
03 to Y. Rows 13 and 23 similarly force 04 to Y. These are all the direct
pair tests: no row has Y at 0 or both 1 and 2. Rows avoiding both 1 and 2
also avoid 0, so an N-linked pair of them would violate the rule on 01.

Legality forces 12 to Y: otherwise 1234 is an N four-clique. Edges 01 and
02 are different. Changing either alone to Y preserves legality and all
permitted plans. No new N violation is possible, and a new Y triangle would
need a passing row with Y at 0. Changing both gives a Y triangle on 012.

Now take rows 3 and 24 with mutual N. Both rows pass. Their common N set
is exactly 01. Their joint rejection forces 01 to N; there is no alternative
reason. Rows 3 and 14 force 02 to N in the same way. Thus exact observations
recover every edge even though the positive constraints admit alternatives.
For a genuinely undetermined edge see `LiveFutures.liveFuture`: the paths
there differ at ab and agree on every plan.

[check_signed_recovery.py](check_signed_recovery.py) checks the example.
For [3,4], rows and N-linked doubles suffice on legal parents. A minimal
rejection with two or more new sites can depend on old edges only when it
uses at least two old sites. This leaves just two new N sites. The remaining
possibilities depend only on the specified contacts, not on the old edges.
