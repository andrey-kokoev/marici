# Observable clique absences

Fix labeled old sites V, two colors, and forbidden orders r_c. Use a nonempty
family A of legal parents. A common plan must pass on every parent. The
empty test handles legality separately if illegal parents are allowed.

## What a plan can test

Choose a color c and a set J of new sites that form a c clique. Let P be
the old sites joined in color c to all members of J. When |J| ≤ r_c the
plan requires that P contain no old c clique of order s = r_c − |J|.
Include J empty, and count the empty set as a clique. Every forbidden
clique splits into exactly such an old part and a new part.

[MaskedClique.agda](MaskedClique.agda) expresses this split by pulling a
requirement back through each addition. `skip` leaves its order unchanged;
`use` lowers the order by one and restricts its sites. `conflict` and
`complete` prove both directions. `necessaryAbsence` and `sufficientAbsence`
characterize future closure membership by the absence of every clique
excluded by some common plan. These proofs use no search or choice.

## Remove the plan variables (mathematical deductions)

For |S| = s ≤ r_c, write S ∈ E_c(A) when a common plan has such a J with
S ⊆ P. Thus E records exposed **absences**, not existing cliques. Let Q_c
be the union of the parents' labeled c cliques up to order r_c, including
the empty clique. No member of Q_c belongs to E_c.

There is a direct test for E from Q. Take a set K of r_c − s labels. Assign
each old site v a subset M_v of K. Require:

1. M_v is empty for every v in S.
2. For every B in Q_c, |B| + |K \\ ⋃_{v in B} M_v| < r_c.
3. For each opposite-color boundary clique D of order r_opposite − 1,
   the intersection of M_v over v in D is empty.

Existence of these sets is equivalent to exposure. In a witness plan keep
only J, relabel it K, and let M_v be the labels joined to v in the opposite
color. Deletion preserves legality. Rule 2 excludes exactly the c violations:
all labels outside the union join the whole old clique. Rule 3 excludes the
opposite violations since at most one new site can be in such a clique.
Conversely use color c inside K and these cross contacts. This proves the
claim. The proof uses two colors; no deletion of an old site is permitted.

One can compute all S of a given order together. Use Boolean variables
m_vi for membership and z_v for membership in S. Conjoin rules 1–3 and
|S| = s. Eliminate each m by replacing F with F[m=0] OR F[m=1]. The
result is a predicate on old labels only. This is symbolic projection, not
a loop over future plans. It need not be cheap. Different labels in K can
need different contacts. Do not assume a repeated row.

## Exact recovery and update

A legal H passes all common plans of A iff no c clique of H lies in E_c(A).
In particular, two families have the same common plans iff their E tables
agree: common plans define E, and a plan is common iff every old S of the
required order inside every demand P belongs to E. Necessity uses that
very plan. For sufficiency, an actual old clique cannot belong to E.

Let U_c be all old subsets of order at most r_c outside E_c. This includes
actual cliques and absences that no common plan can test. Replacing Q by U
in the plan rejection test changes no answer: a common plan never uses a
member of U as a demanded old set, and Q ⊆ U. In particular, U is the
largest table of forbidden old parts with this behavior. It need not be a
clique complex. Never infer a larger entry from its pairs.

For a common row x, copy U to the old sites. Also insert B ∪ {apex} for
each B in U_c of order below r_c with x(v)=c throughout B. Call the result
W_c. Apply rules 1–3 to W in place of Q to get the child E. To see why,
split any child demand according to whether its old part uses the apex.
The two possibilities are precisely the two terms of W, so rejection by
W equals rejection by U after prefixing x. Projection still applies to W:
a forbidden pattern persists when extra new sites are added, and the union
and intersection tests use only table membership. No graph realization of
W is needed. Thus the observable representation updates without recovering
the parent. For a noncommon row the common plan language becomes empty.

## A masked absence with a legal continuation

Under [3,3], take the Y path a-b-c-d of `LiveFutures.agda`. Its only passing
row is YNNY. The Y pair ac is absent but cannot be tested: the new site
would need Y at both a and c. The Y pair ad is absent and can be tested by
that row. The other path a-c-b-d actually has the Y edge ac, yet the two
paths have identical futures. This explains which distinction is hidden.
An exposed absence rules out any state with that clique. It does not say
that changing just that edge would preserve legality or all other tests.
