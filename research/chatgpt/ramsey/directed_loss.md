# Collective loss with a fixed observation direction

**Question:** Can different templates be necessary when the same parent must
pass every distinguishing test? **Answer:** Yes. Even the block and all its
contacts to the original sites can stay fixed. Only the contacts between the
block and the proposals need to change.

## Construction for [3,k], k >= 4

Put m = k - 2. Use two ordered old sites a,b. The contact ab is Y on H and
N on G. Keep this order, with no extra marks. Propose c followed by an
ordered set D of m sites. Use these Y contacts on both sides:

    ac,  bd and cd for every d in D.

All other proposal contacts are N. Call c the center and D the leaves.
Keep all specified contacts when taking subsets. For k=4 use a=0, b=2,
c=1 and D={3,5}. This removes proposal 4 from [the earlier example](collective_loss.md).

Both full configurations are legal. The Y graph is bipartite with parts
{a} union D and {b,c}. An N clique that meets D excludes b,c, so has size
at most m+1. One that misses D has size at most three. Legality passes to
all subsets.

We require a suffix that **passes on H and fails on G**. A rejecting clique
must contain ab, the only difference. Thus it is N. No proposal joins both
endpoints in N. This excludes reuse, not by assumption but by the contacts.
Retain just the other m sites X of this clique. All contacts within X and
from X to a,b are N. This is the only possible old witness up to fresh labels.
It passes on the old H because ab is Y. Extra suffix sites cannot remove a
violation on the retained block.

## Why the full proposal blocks every assignment

The N clique {a} union D has order k-1. Thus each x in X must join at least
one leaf in Y. Since c joins every leaf in Y, this forces cx=N to avoid a
Y triangle. Now {b,c} union X is an N clique of order k on H. No assignment
works. Consequently L(H+P) is contained in L(G+P), where P={c} union D.

The inclusion is strict. A row z with Y set {a,b} passes on G: ab is N,
and its N neighbors are the proposals, which contain no N clique of order
k-1 because c joins the leaves in Y. On H the triangle abz rejects.
Thus this is directed loss, not equality of the two languages.

## Two fixed assignments certify minimality

In both templates keep X as above. Use N for every unspecified contact.
On G the clique {a,b} union X always rejects, independently of the proposals.

1. **Delete the center.** Join all of X to all of D in Y. On H without c
   the Y graph is bipartite with parts {a} union D and {b} union X.
   An N clique meeting D excludes b and X. One missing D cannot contain
   both a and b. In either case it has at most m+1 sites.
2. **Delete any one leaf.** Fix x0 in X. Join x0 to c in Y. Join every
   other site of X to every leaf in Y. The Y graph on H is bipartite with
   parts {a,x0} union D and {b,c} union (X minus x0). An N clique meeting
   a remaining leaf can use only the m-1 remaining leaves, a and x0.
   One missing D and containing c excludes a and x0, so can use at most
   c,b and m-1 block sites. One missing both D and c cannot contain both
   a and b. Each case gives at most m+1 sites.

The same second assignment works for every choice of the deleted leaf.
Further deletions preserve legality on H and keep the rejecting clique on G.
Thus P is a minimal directed loss. It has Y contacts cd and N contacts
between leaves. The [monochromatic certificate theorem](collective_loss.md)
excludes a single template for all deletions. The first template certifies
only c (the clique {b,c} union X persists if any leaf is removed). The
second certifies precisely D (the clique {a,x0} union D persists without c).

## What determines the conflict?

The old witness does not change. Its possible extensions do. Every block
site must meet a leaf in Y, but at least one must meet the center in Y.
No site can do both. Removing a leaf releases the first requirement for x0;
removing the center releases the second requirement for the whole block.
This separates the existence of one old witness from the existence of one
assignment that works after each separate deletion. In particular, neither
a change of direction nor a choice of different old cliques is necessary.

The directed preservation complex is the boundary of the proposal simplex.
Its minimal repairs are the singleton omissions. The structural complex and
the two-direction preservation complex are both the full simplex, since
the reverse row works on every subset. Thus forgetting direction can hide
an entire minimal dependence even when the pair of parents is fixed.

## Scope

This is a mathematical proof for the specified family. The abstract
`noSingle` lemma in [ObservationRepair.agda](ObservationRepair.agda) does
not formalize this construction. [check_directed_loss.py](check_directed_loss.py)
checks the two assignments and the reverse row for k=4,5,6,7. The general
exclusion of all assignments follows from the forced contacts above, not
from those checks. Deletion compares selections. No reversible move is
proposed. R(F(s))=s is unverified. F(R(t))=t is unverified.

**Unanswered:** For one fixed old block, which constraints on its contacts
to proposals determine whether the separate legal assignments can be made
consistent on their shared sites?
