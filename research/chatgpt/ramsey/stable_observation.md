# The least observations that preserve construction

Fix a rule and ordered sites. Use total addition, including illegal results.
A failed branch stays in the family. The empty plan tests legality.

## Two orders

Start with legality at each size. Require the observations to include the
pullback of each test along each specified row addition. The least such
family consists of finite plan tests: the pullback of p along x is next x p,
and induction generates every plan from done. This statement concerns
predicates up to mutual implication. It does not assert that every plan is
irredundant. If arbitrary intersections are required too, take intersections
of plan tests. Pullback commutes with intersections.

More observations give smaller state closures. Let D(A,h) be any relation
at each size. Assume:

* If D(A,h) and all of A are legal, h is legal.
* If D(A,h), then D(a_x A, a_x h) for each x, with a_x the addition map.

Then h passes every plan common to A. Induct on the plan. Use the first
assumption for done and the second for next. Thus D is contained in future
closure C. Conversely C satisfies both conditions by the empty test and
`ContactPolarity.Futures.Evolution.advanceClosure`. So C is the **greatest**
such relation, even without assuming closure axioms for D. This is the
state version of the least observation result. It concerns positive tests,
not arbitrary encodings or a minimum number of tests.

## A structural sufficient condition

Pool the labeled monochromatic cliques of all parents in A, by color and
order, including order zero. Cover(A,h) means every such clique of h occurs
in the pool. The formal test uses existence of a clique inside any specified
site subset. On finite sites one can take that subset to be the clique itself.
The empty clique requires a parent even if there are no sites.

* A forbidden clique in h would occur in some parent. Thus Cover preserves
  common legality.
* Each child clique either stays on the old sites or contains the new site.
  In the latter case take its old part inside the appropriate contact class
  of x. Find a parent there, then attach the new site with the same x.
  This proves stability under addition.

Apply the greatest-relation theorem to obtain Cover(A,h) ⇒ h ∈ C(A).
Different cliques can use different parents. For example, on three sites
under [4,4], take parents with colors YYN and NNY in edge order 12,13,23.
They cover YNY together, but neither covers it alone. All three graphs are
legal. Every row passes both parents because neither has a monochromatic
triangle. Do not form a clique from
edges in different parents: the pooled edges also contain every Y edge,
but neither parent has a Y triangle.

The converse fails even with live parents under [3,3]. `LiveFutures.liveFuture` proves
that the Y paths a-b-c-d and a-c-b-d admit the same plans. Each admits a
row. The first has a Y edge ab and the second does not. Thus one can recover
common plan acceptance from pooled clique data but not conversely.

[StableObservation.agda](StableObservation.agda) proves `Bound.greatest`,
`moveCover`, `legalCover` and `forecast`. The predicate-generation argument
and the examples above are deductions, not extra Agda declarations.
