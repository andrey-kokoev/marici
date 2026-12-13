# A graded basis for complete construction observations

**Question.** What replaces the path test outside matched graphs?

**Answer.** A set of positive and negative contact clauses replaces the
implications. After projection it suffices to keep maximal common masks,
separately by color and grade. No actual parent table is needed to decode.

## Specification

Use two colors with prohibited orders r_c. Fix finite ordered old labels V,
marks and a legal parent G. A plan specifies every contact incident to its
new sites. For a monochromatic c-clique J of new sites, the demand mask P(J)
is the intersection of their old c-neighborhoods. Its old grade is s=r_c-|J|.
The demanded condition is that P(J) contain no old c-clique of order s.
Use P(empty)=V; grade zero prohibits J outright. Consider all J up to r_c.
The [demand split](masked_clique.md) says these tests suffice by splitting
every prohibited clique into old and new parts. Write t=|J| for block size.

For c,t keep the inclusion-maximal masks from passing plans at that grade.
Call this antichain M_G(c,t). It is enough to use passing monochromatic
blocks of size t: discard all other new labels, keeping the old labels fixed.
This preserves both legality and the mask. At t=0 keep V. At t=r_c the
family is empty. The empty family and the family containing only the empty
mask have different meanings.

## Recognition and comparison

A plan passes iff for each J some Q in M_G(c,t) contains P(J).

* If it passes, the demand itself occurs. Enlarge its mask among the finitely
  many realized masks at that grade until maximal.
* Conversely a passing witness for Q proves the absence of every relevant
  old c-clique inside Q, hence inside P(J). Apply the demand split. Witnesses
  for different demands need not coexist and need not be the proposed plan.

Consequently L(G) is contained in L(H) iff each entry of M_G is contained
in some entry of M_H of the same color and grade. Necessity transfers the
witness. Sufficiency composes inclusions during recognition. Equal languages
are equivalent to equal maximal antichains, since mutual containment between
antichains gives equality. For comparison of legal parents on fixed labels,
only grades s>=2 with t>=1 can distinguish: tests of grades 0 and 1 depend
only on the plan and the label set. When decoding without those bands test
t= r_c directly as failure and s=1 by P(J) empty. The empty prefix checks
parent legality separately.

[DemandBasis.agda](DemandBasis.agda) proves recognition, inclusion and
comparison for any represented table. `real` supplies a passing witness for
each entry. `cover` supplies a containing entry for each realized demand.
The finite maximal choice, removal of other new labels, and calculations
below are mathematical deductions, not additional Agda theorems.

## Derive the table from clauses

Fix a c block K of t new sites, 1 <= t < r_c. Use a Boolean variable b_vi
for each old site v and i in K. True means the contact is **opposite** to c.
The Y/N assignments inside K are fixed to c. Require:

1. For every nonempty J subset K and old c-clique D of size r_c-|J|,
   at least one b_vi in D times J is true.
2. For every i in K and old opposite boundary clique F of size r_opp-1,
   at least one b_vi for v in F is false.

The first clauses hit every possible c obstruction. The second exclude every
opposite obstruction, since it can use only one new site. These are exactly
the acceptance conditions. The true contacts form a transversal of the first
family of rectangles, subject to the second family's restrictions. Shrinking
a transversal cannot violate the second clauses. Thus it suffices to use
inclusion-minimal transversals and discard any that fail the second test.
Each retained true contact is the sole hit of some rectangle: otherwise it
could be removed. This gives a local reason for each contact in the witness.

Project each surviving transversal X onto old labels, then complement in V:

    P = V minus {v : (v,i) in X for some i}.

Keep maximal resulting P. Shrinking X enlarges P, so this procedure gives
exactly M_G. Projection can identify different witnesses. Minimizing only
on old labels before enforcing the clauses is not justified. In particular
different new sites can require different contacts. This is a graded version
of [one-row saturation](Saturation.agda), not a claim of cheap computation.

## What the logical consequence means

For a proposed mask P, set all b_vi on P times K to false. The remaining
clauses are inconsistent iff no retained mask contains P. Thus the forbidden
masks are precisely the positive consequences that force an opposite contact
somewhere on P times K. A direct grade-s clique in P is one reason. A second
reason is that every attempt to keep P clear causes an obstruction elsewhere.
An exclusion alone does not tell which reason applies. Nor does a list of
available small probes certify every larger row.

Example from [matched observation](matched_observation.md): use [3,6],
five matched pairs indexed 0..4, and directed arcs 0->1, 1->2, 3->4 in
addition to the matching. Compare with the same graph plus 0->2. Reachability
and every passing two-Y-contact probe agree (2 cannot reach 0). A row with
Y contacts L0,R2,L4,R3 passes only before adding 0->2. The path 3->4 still
works, but the new direct contact makes a Y triangle. Thus even the full list
of minimal Y sets need not determine all rows. Both polarities matter.

For [3,4], use parents on 0..5 with Y contacts 13,23,04,05,25 and with the
extra contact 03, respectively. Both single-row bands agree. For two N-linked
new sites take Y neighborhoods {2,4} and {1,5}. Their common N mask is {0,3}.
The first parent rejects (N four-clique); the second accepts. This is the
higher-grade difference in [reverse construction](reverse_construction.md).
[check_demand_basis.py](check_demand_basis.py) checks both examples and
compares the decoded bands with complete [3,4] signatures.

## Composition without a parent table

For a known passing prefix p, a child entry in band c,t comes from a block
K on the enlarged labels. Keep it exactly when the parent decoder accepts
p followed by K. Take maximal common c masks on the enlarged labels, including
prefix sites. This implements the left quotient directly. For common futures
of a family, use the same trial block for every parent decoder before taking
maximal masks. Independent witnesses in different parents do not by themselves
certify a common block. This composes tests and prefixes, not arbitrary graph
identifications with unspecified cross contacts. These are observation
calculations, not marked inverse moves. Neither marked round trip is claimed.
