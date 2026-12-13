# Combine two partial assignments to one observation

**Question:** When can legal assignments on A and B be combined?
**Answer:** They must agree on the shared contacts. Their union must also
exclude each prohibited clique that uses a private site from each side.
The same minimal loss can fail these tests in different ways for different
splits.

## Fixed data and exact test

Fix the rule, two legal ordered parents with unchanged marks, the direction
of the observation, and all contacts of the proposals P = A union B. Require
common structural legality on P. Fix one observation block W, its old and
internal contacts and any identifications with proposals. The original block
passes on one side and already rejects on the other. Keep the entire block
on both sides of the split, even when an identified proposal is absent.
Treat identified sites as fixed block sites, not variables. For simplicity
omit these sites from A,B below. This is a test for one block, not a claim
that distinct blocks must agree. The complete directed test takes the union
over blocks and identifications.

Write E(S) for all assignments of block contacts to S that preserve legality
on the passing parent. Set I = A intersection B, U = A minus B, V = B minus A.
The private assignments u,v refer to U,V. A shared assignment i refers to I.
Then

    E(P) = {(i,u,v) : (i,u) in E(A), (i,v) in E(B), not M(i,u,v)}.

Here M says that a prohibited clique uses a site of U and a site of V.
It must also use W, because the parent with all proposals is legal. The
restriction of a global assignment gives both legal parts. Conversely, the
shared contacts give a unique union. Any violation that misses U or V was
already tested on one side. This proves both implications. No condition on
extra suffix sites is necessary: the block already rejects on the other side.

For nonempty local families, there are two disjoint cases of failure:

1. Their projections onto I have empty intersection.
2. The projections intersect, but **every** agreeing pair has a mixed violation.

One failed pair does not prove the second case. If no mixed violation is
possible, projection onto I alone is sufficient.

## Which private contacts must remain available?

Enumerate the candidate mixed cliques by color. Check all fixed contacts
first. Discard candidates that have a wrong fixed contact. Each remaining
candidate requires specified values on some block contacts. Keep only the
private contacts that occur in these requirements, together with the shared
contacts. Project the **legal** local tables onto these coordinates before
combining them. Each retained tuple has a legal local completion. Any two
such completions of an agreeing pair give the same mixed test, because all
contacts read by that test are retained. This proves an exact existence test,
not recovery of discarded assignments. It does not assert that every retained
contact is necessary.

For fixed i there is also an exact substitution criterion. For legal u let

    R_i(u) = {v : (i,v) in E(B) and not M(i,u,v)}.

A legal u' can replace u without losing a permitted partner exactly when
R_i(u) is contained in R_i(u'). Equality is necessary and sufficient for
interchangeability against every legal right partner on this fixed split.
If two sets differ, a partner in their difference separates them. This
criterion need not persist when the opposite side or its contacts change.

## One directed loss, two splits [3,4]

Take old sites a,b in that order, with ab=N in G and ab=Y in H. No extra
marks. Propose d,e,f,g,i,j in order. Here i and j denote sites. Use Y on

    ad af be bg dj ej fi gi dg ef ij

and N elsewhere on proposals. Both graphs are legal (checked directly by
[check_observation_join.py](check_observation_join.py)). Require G to pass
and H to fail. The rejecting clique must be a Y triangle on ab. No proposal
joins both old sites in Y. Thus a fresh z with az=bz=Y is necessary and
sufficient if its row is legal on G. This includes all possible observations:
keep just the rejecting triangle from any successful suffix.

Each of d,e,f,g joins an old endpoint in Y, so its contact to z must be N.
The N triangle dei forces iz=Y. The N triangle fgj forces jz=Y. But ij=Y
excludes this pair. With the four forced N contacts, the only possible
violations are deiz, fgjz and ijz. Indeed the N triangles on the proposals
are exactly dei and fgj, and only i,j can join z in Y besides a,b.

Remove d or e and use only jz=Y among proposals. Remove f or g and use only
iz=Y. Remove i or j and use the other site in Y. Thus every single deletion
works. Further restrictions still work. The full set is a minimal directed
loss. It also shows that one fixed fresh row suffices for collective loss.

| A | B | Shared sites | Result |
|---|---|---|---|
| deij | fgij | ij | A forces iz=Y, jz=N. B forces iz=N, jz=Y. No agreement. |
| dei | dfgj | d | Both require dz=N. The unique union creates triangle ijz. |

The split changes neither the parent nor the proposals nor the observation.
It changes which obstruction each local test can detect. In the first split
both sides already test ijz. In the second split neither side can test it.
Thus the type of failure is a property of the split, not of the minimal
conflict alone.

## Scope

[ObservationJoin.agda](ObservationJoin.agda) proves the abstract decomposition
`split` and `glue` for a violation given as local or mixed. It proves the
projection rule, failure classification with explicit decision hypotheses,
and one-way substitution. The clique reduction, projection of private contacts
and the example are mathematical deductions with the example checked by
Python. No reversible move is proposed. R(F(s))=s is unverified. F(R(t))=t
is unverified.

**Follow-up:** [Partner futures](partner_future.md) gives a counterexample to
persistence and an exact criterion for stable equality under further additions.
