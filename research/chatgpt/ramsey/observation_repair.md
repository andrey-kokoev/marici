# Minimal loss of a distinction

**Question:** How can we tell which additions are necessary to block all
observations? **Answer:** For each addition identify a test for which every
active obstruction uses that addition. The tests can differ.

## Domain and witnesses

Fix the rule, two legal parents on the same ordered labels with the same
marks and different complete future languages, and a finite set P of proposed
sites with all old and mutual contacts specified. Select sites, not contact
flips. A selection S passes if legal on both parents and if their resulting
complete future languages differ. Do not drop a parent when a selection fails.

Use all [observation templates](obstruction_projection.md), in both directions.
A template fixes a monochromatic witness block W accepted on one original
parent and rejected on the other, an identification of some block sites with
proposals, and all necessary cross contacts. Retain consistent assignments
only. For each prohibited clique on the accepting side with all proposals
present, take its proposal labels outside W as a support. Also include in
**every** template the proposal supports of the prohibited cliques on either
parent without W. This last step permits an illegal full proposal.

Write F_t for the supports of template t. A support is active at S if it is
contained in S. A template works if it has no active support. Equivalently,
S is legal on both parents and we can append the missing block sites W minus S
to distinguish the results. Conversely, from any distinguishing suffix keep
one rejecting clique. Its proposed and fresh parts form W. The proposed part
is reused; complete unused contacts arbitrarily. No support of this template
is active. This is the projection argument applied only to a legal S.
The template list is finite up to fresh labels because W is part of one
prohibited clique. No search over future histories is required in the proof.

## A certificate for minimal failure

S is a minimal failing selection if and only if both conditions hold:

1. Each template has at least one active support.
2. For each i in S there is a template t_i such that **every** active
   support of t_i contains i.

Necessity: choose a template working on S minus i. Every support that blocks
it on S must use i. Sufficiency: every proper subset omits some i, so t_i
works there. Condition 1 still rejects S. Check common legality separately:
a legal minimal failure is a pure loss of information. An illegal minimal
failure is already a minimal common structural conflict. For a legal S,
every active obstruction in t_i uses both i and a site of W outside S.
Otherwise it would contradict the legality of S or the certificate.

This gives a test for two different mechanisms. At a minimal pure loss S,
one template can certify necessity for **all** i exactly when it has an
active support equal to S and no smaller active support. Equivalently S is a
minimal support of some template. Otherwise different alternatives are
necessary. In the latter case no single template changes from working on
all proper subsets to failing on S. This criterion does not say that one
blocked template suffices to prove loss. Condition 1 is still essential.

## Dual repair computation

A repair R omits proposals so that P minus R passes. Write Tr for the
inclusion-minimal hitting sets and min for inclusion-minimization. Then

    minimal repairs = min (union over t of Tr(F_t)).

The complement of R works for t exactly when R hits every support of t.
Minimize across templates, not only within each template. The empty support
family has the empty repair. With no working alternative even at the empty
selection there are no repairs. These conventions also cover residual tests.

For several required distinctions on a fixed family of parents include all
common legality constraints in each template. A repair must work for each
distinction, possibly with different tests. Take minimal unions of one
minimal repair per distinction. With no requirements use structural repairs
alone. This follows by taking a contained minimal repair for each requirement.

Once A is accepted, retain precisely the minimal repairs disjoint from A.
Indeed, this restriction is downward closed, so a smaller repair could not
have been excluded. Thus the same [link law](proposal_link.md) holds for
preservation. A selection fails exactly when it hits every minimal repair.
A minimal failure S has, for each i in S, a minimal repair R_i meeting S
only at i: minimize the repair P minus (S minus i). Conversely these private
intersections and failure certify minimality. Unlike templates, the R_i must
be distinct for different i. The minimal repair family is independent of the
chosen representation of tests. It predicts preservation for this pair and
proposal, not the identity of a surviving test or the whole future language.

For the [two-site loss](construction_memory.md) under [3,4] with AB=N, the
minimal repairs are {A} and {B}. Accept A and only {B} remains. Accept both
and no repair remains. The input example is the previous result, not a new
search. Neither deletion here nor a counterfactual repair is a reverse move.

## Proof scope

[ObservationRepair.agda](ObservationRepair.agda) proves restriction, the
certificate (`necessary`, `sufficient`), contact duality (`dual`), the local
and global minimum criterion (`extract`, `combine`) and `filterLaw` for an
abstract template/support relation. Necessity and duality use an explicit
resolution hypothesis: for each mask give either a blocker per template or
one working template. Finite decidable tables supply this. The reduction
from cliques, the several-pair formula and the private repair interpretation
are mathematical deductions. Neither round trip for full marked states is
verified. No reversible operation is proposed.

**Unanswered:** Can a legal contact configuration force a minimal pure loss
for which no one template certifies all one-site deletions? For this question
use the full template family, not a selected subfamily of observations.
