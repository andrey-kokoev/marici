# Which observations survive construction?

Use a fixed rule and ordered labels. A test is a specified finite plan,
including its contacts between future sites. The empty plan tests legality.
Write R(g,p) for acceptance, as in [Forecast.agda](Forecast.agda).

## Positive information

A↑ contains the tests passed by every state in A. B↓ contains the states
that pass every test in B. Thus A ⊆ B↓ iff B ⊆ A↑. Write C(A) = A↑↓ and
T(B) = B↓↑. Both closures are extensive, monotone and idempotent. The
triple laws A↑↓↑ = A↑ and B↓↑↓ = B↓ give inverse maps on closed families.
Equality here is mutual inclusion, not equality of implementations.

A state h belongs to C({g}) iff every plan accepted by g is accepted by h.
This is inclusion, not equality. Mutual membership is `Forecast.Future`.
Distinct states with equal futures cannot be separated by this closure.
For arbitrary A the common tests form an intersection of plan languages;
the closure contains all states whose language includes this intersection.
It need not recover A, individual marks or a chosen construction history.

## The composition law

Write a_x(g) = add g x and a_x A for its direct image. For every A and x,

    C(a_x C(A)) = C(a_x A).

Suppose all children generated from A pass q. Every parent in A then
passes next x q. By definition every parent in C(A) passes that same test,
so all of its children under x pass q. The other inclusion uses A ⊆ C(A).
Thus insertion of closure between successive specified additions does not
change the final closure. On closed families the operation is A ↦ C(a_x A).
Its common tests are precisely the suffixes q for which next x q was common
before the addition. This is a well-defined update, not selection of x.

The formal map includes illegal children; they fail every plan, including
the empty one. For actual construction require x to pass on all parents
and the parents to be legal. Do not discard failed children: filtering
would change the common-test semantics.

## Recovery from branches

Membership h in C(A) is equivalent to both conditions:

1. If all members of A are legal, h is legal.
2. For every x, a_x(h) belongs to C(a_x A).

Split a plan into the empty plan or a first row and a suffix. This recovers
closure membership from all branches, not the parent from one branch.
[ContactPolarity.agda](ContactPolarity.agda) proves the polarity laws,
`Evolution.advanceClosure`, `Evolution.recoverClosure`, `Composition.early`
and `Composition.late`, and the singleton interpretation.

## Criterion for other observations (mathematical deduction)

For any source and target test relations and total map f, let C and D be
their state closures. The following conditions are equivalent:

1. D(f C(A)) = D(f A) for every A.
2. For each target test q, the source set S_q = {g : f(g) passes q} is
   C-closed.
3. Each S_q is an intersection of source test extents (sets of states that
   pass a test), with the empty intersection allowed.

For 1 ⇒ 2 take A = S_q. All f(A) pass q, hence all f(C(A)) pass q.
For 2 ⇒ 1 any q common to f(A) has A ⊆ S_q, so C(A) ⊆ S_q. Use extensivity
for the converse. Conditions 2 and 3 agree by the definition of closure.
When 2 fails, S_q itself is a witness: some state in its closure loses q
after f. A literal prefix test is sufficient but not necessary.

For one-row tests the [face counterexample](contact_language.md#how-an-addition-changes-independent-directions)
violates this criterion. Both parents pass every row. After the same x,
the all-Y continuation distinguishes them. In contrast, all-plan tests
contain the literal prefix. No claim of a smallest test basis follows.
