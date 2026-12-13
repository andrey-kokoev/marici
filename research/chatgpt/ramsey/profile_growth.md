# When does a grade-one observation predict the next observation?

**Question:** If two parents give the same complete labeled grade-one tests,
will they still agree after the same legal addition?

**Answer:** No. The tests determine the legal rows. They do not determine
which pairs of rows can use a Y contact between the new sites. This missing
test is necessary and sufficient for agreement after every first addition.

## Scope and observation

Fix the ordered sites, marks and rule [h+1,3], with h at least two. Use legal
parents with a Y clique of size h. Use all initial cores, no extra filters,
and the [grade-one demand test](profile_fano.md). Retain each core as a set
of labeled sites and all its inclusion-minimal failing demands, including
an empty list if necessary. This is before a cut or a merge. Do not require
pairwise intersections or exclude universal rows or columns.

Write X for the N sites of an incoming row. Let E be the family of legal X.
The cores are exactly the inclusion-minimal members of E. For a core K,
K union D already meets every Y clique of size h. Thus a demand D fails
exactly when K union D is not in E. This gives the observation from E.
Conversely X is legal exactly when it contains a core K and contains no
minimal failing demand for K. A legal X contains such a K by finiteness.
For the converse take D = X minus K. This also covers E empty: no core exists.

## Exact test for one further observation

Compare parents with equal E. For X,Z in E define B(X,Z) to be true if the
old sites outside X union Z contain a Y clique of size h-1. Allow X = Z.
Add p with row X. A second site with old row Z can use:

- N to p exactly when X and Z are disjoint;
- Y to p exactly when B(X,Z) is false.

These are the two shared-clique tests in [Continuation.agda](Continuation.agda).
Restriction excludes all Z outside E. Hence for fixed X the two child
observations agree **if and only if** the two functions B(X,-) agree on E.
Indeed the two tests determine the entire child row family. Conversely the
child observation recovers that family, including the entry at p, so it
recovers every B(X,Z). The old Y clique of size h persists in the child.
For agreement after every addition compare B on all of E times E. This is
a one-step criterion, not a prediction for arbitrary plans.

## One contact that the observation cannot detect

Fix [4,3] and the order a,b,c,d,e. Keep all marks unchanged. Specify all N
pairs below. Every other pair is Y.

- G: ae, be, cd.
- H: ae, be, cd, de.

Neither N graph has a triangle. The only Y triples in each are abc and abd:
e cannot join a Y triple with a or b, and cd is N. Neither parent has a Y
four-clique. To meet both triples an N row must include a or b, since it
cannot include both c and d. This excludes e. In either parent E consists
of a nonempty subset of {a,b} and at most one of {c,d}. Thus even all
labeled tests for independent flips of one row agree at every legal center.
For each core {a} or {b} the minimal failing demands are {e} and {c,d}.
The singleton failure at e hides the color of de.

Add p with X = {a,b}. Every legal old row Z meets X, so N to p is impossible.
For Y to p, Z must meet each Y pair among c,d,e. In G these pairs are ce
and de. No Z can meet both: e is excluded and c,d cannot occur together.
Thus G+p is saturated. In H the only such pair is ce. Exactly the rows Z
that contain c pass. Thus H+p has cores {a,c} and {b,c}. For example,
Z = {a,c} with Y to p would form a Y four-clique with p,d,e in G+p,
but passes in H+p. No change of rule is needed.

## Status and recovery

A finite comparison of labeled triangle-free N graphs suggested this pair.
The deductions above do not depend on the search or assert minimal order.
They are prose proofs, not new Agda theorems.

For the actual addition the source is the full legal ordered marked parent
with chosen legal row X. The target is the full ordered marked child with
last site p, the same marks on old sites and the fixed rule. F appends p;
R reads its row and restricts to the old prefix. R(F(s)) = s since all old
contacts, order, marks and X are retained. F(R(t)) = t since the prefix and
last row specify every contact in order with unchanged marks. See
[Contact.agda](Contact.agda). The two parents are alternatives, not a proposed
recoloring move. Projection to the observation cannot have a left inverse:
G and H differ at de. No return map from observations is proposed; the
opposite round trip for such a map is unverified.

**Unanswered:** When does a reduced incidence table retain enough information
to update its observations? The example does not impose the intersection
conditions of [profile_reconstruction.md](profile_reconstruction.md).
