# What changes when we accept one proposal?

**Question.** Which minimal conflicts change, and what does the remaining
independence complex omit? **Answer.** A new minimal conflict is a minimal
boundary support that was legal before. The lost maximal choices correspond
exactly to minimal repair sets that contain the accepted proposal.

## Fixed data

Fix [r_Y,r_N], a legal ordered parent V, all marks, and proposal labels
W plus x. Fix every contact incident to a proposal, including mutual contacts.
The full table need not be legal. In this calculation a subset selects sites,
not contact flips. Keep V throughout. The order and marks on surviving labels
stay fixed. Require V+x legal to interpret acceptance of x as a construction.

Let K consist of all proposal subsets legal over V. It is downward closed.
On W alone let B be deletion of x from K (choices without x), and L the link
of x in K (choices compatible with x). Then L is contained in B. This is a
fixed family of proposals, not the complete language of either parent.

## Structural change and minimal conflicts

For S contained in W write F(S) for a prohibited clique in V+S. Write A(S)
for a prohibited clique in V+S+x. Write D(S) for a prohibited clique there
that uses x. Equivalently, for some color c the c-neighbors of x in V+S
contain a c-clique of order r_c-1. Thus

    A = F union D,     L = B minus D.

The minimal supports of F are the inclusion-minimal proposal parts of all
prohibited cliques in V+W. For D use the proposal parts in W of the cliques
through x. In both cases, an included support supplies a violation and any
violation supplies such a support. Let min denote inclusion-minimal members.
Then min A is a disjoint union of:

* members of min F with no **proper** subset in D;
* members of min D that are not in F.

Indeed, a minimal violation in F must already be minimal there. Otherwise
it must be minimal in D. The stated subset tests exclude every smaller
violation in the other family. Equal supports count only once. An old
violation can become redundant but does not become legal.

Equivalently, from the minimal nonfaces of K erase x in every generator,
then minimize. This acts on the supports of the exterior face ideal. Do not
substitute 1 for an exterior generator: its square is zero. For several
compatible accepted labels erase them all and minimize. Intermediate
minimization gives the same result since erasure preserves inclusion.

## Duality and recovery

Let U be the family of illegal subsets of W plus x. Its contact dual U*
consists of repair sets: deleting the set leaves a legal selection. Thus

    A* = deletion of x from U* = F* intersection D*     (on W).

The first equality holds because the complement of a repair not containing
x retains x. The second says a repair must hit both types of violation.
In particular the minimal repairs after acceptance are exactly the original
minimal repairs avoiding x. No new minimal repair needs to be computed if
that original list is available. This is different from erasing x in a
minimal repair, which need not leave a repair.

What information is lost? Complementation pairs minimal repairs of U with
maximal faces of K. Those containing x as a **repair label** correspond to
maximal faces of K omitting x. These faces are exactly

    H = { S maximal in B : S not in L }.

A maximal face of B fails to be maximal in K precisely when x can be added.
Every face of B extends to a maximal one. Hence

    B = L union downward-closure(H).

Recover K by using B without x and L with x. Conversely the recovered K has
exactly the supplied L and H for data arising this way. Each member of H is
necessary in this particular union representation, since no other member
covers it. This does not assert minimum memory among arbitrary encodings.
One can equivalently retain the missing minimal repairs, those containing x.
These are statements about families of subsets, not recovery of contacts.

## A difference that the new conflict conceals

Under [3,4] fix old u,v,w with vw Y, uw N and vary only uv. In both tables
use the same proposals a,b,x. Their incident Y pairs are wa, wx, ax, bx;
all other proposal contacts are N. Each proposal is legal alone. Without x,
the only possible violation is the N clique uvab, present just when uv is N.
The only prohibited clique using x in either table is the Y triangle wax.
Thus L in both cases consists of the empty set and {b}. Even the exact new
prohibited cliques and the link together do not recover B. H is {{a}} for
uv N and {{a,b}} for uv Y. This does not compare full future languages or
all lower-order clique changes. [Check the example](check_proposal_link.py).

## Proof scope

[ProposalLink.agda](ProposalLink.agda) uses [FamilyGrowth](FamilyGrowth.agda)
and [ContactDuality](ContactDuality.agda). In the ambient graph g on V+W,
select S by retaining V and the labels in S (N denotes selected). The proofs
allow any monotone selector. `omitX`, `split`, `keep`, `create`, `legal` give
the two slices and the violation split. `classify`, `birth`, `survive` prove
the minimal-conflict rule in both directions. `hit` and `dualLink` give both
dual identities. The support, minimal repair and recovery deductions above
are mathematical proofs. This is not a proposed reversible marked move.
Recovery of the full marked source after a forward step is unverified;
reconstruction of the full marked target after a reverse step is unverified.

**Unanswered.** For a required distinction between two parents, what plays
the role of a boundary support? A proposed deletion can lose one test but
leave another. Determine how to track all surviving alternatives, including
tests that reuse accepted proposals, before inferring loss of a distinction.
