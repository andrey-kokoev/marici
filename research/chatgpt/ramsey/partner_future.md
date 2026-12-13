# Partner equality after further additions

**Question:** Does equality of current partner sets persist when the right
side grows? **Answer:** No. Compare the permitted future tests for each
current partner. The restriction to proposals legal on both reference
parents can change the answer.

## Domain

Use the [assignment split](observation_join.md). Fix the rule, ordered sites,
marks, original reference parents G,H, direction (G passes), observation
block W, identifications, shared assignment and all current proposal contacts.
Compare legal left assignments u,u'. A test specifies a current right
assignment v, then any finite sequence p of new right sites, including all
mutual contacts and contacts to existing sites and W. It fixes the same
labels and contacts in both comparisons. An empty sequence is allowed.

Call p permitted if the proposals without the fresh part of W are legal
on both reference parents, including all current proposals. Keep identified
sites as proposals. This restriction does not depend on u. For a current
partner v write K(u,v) for the legal graph on G with proposals and the entire
block assigned by u,v. H with the block already rejects. The test passes if
v is a partner and p is legal on K(u,v). We compare assignments, not just
whether some partner exists. No proposal can revise a previous contact.

## Current equality can fail at the next site [3,4]

Let ab=N on G and ab=Y on H. Use ordered sites a,b and proposals i,q,
with no extra marks. Use Y only on aq among proposal contacts. The fresh
observation z joins a,b in Y. Compare iz=N and iz=Y. The right site q must
have qz=N to avoid triangle aqz. That choice works for both left assignments.

Add right site p with ip=Y and all other proposal contacts to p in N.
This is legal on both reference parents. The right assignment qz=N, pz=Y
works for iz=N. For iz=Y it creates triangle ipz. The choice pz=N still
works for both. Thus the new partner sets differ even though neither is
empty. This is not recovery of a lost language distinction: the original
comparison tested only the current partners, not their future tests.

## Exact test for stable equality

First compare the current partner sets. For each common v, each color c and
1 <= t <= r_c - 2, form a table on the labels of K(u,v). A set D is exposed
if some permitted block of t fresh sites passes on K(u,v), is monochromatic
in c and joins every site of D in c. For t=1 only the join color matters.
Record the maximal common c-neighborhoods, as in the graded observation
table, **after** imposing the reference-parent restriction. D is exposed
exactly when it lies in one recorded set. D need not be a clique on the
passing side.

The following are equivalent:

1. The assignments give the same right partner sets after every permitted
   history, including the empty history.
2. Their current partner sets agree and these tables agree for each common v.

For necessity, keep each exact test, including all its contacts. If it passes
on one side, it passes on the other, so every exposure transfers. For
sufficiency suppose a history passes on one graph but fails on the other.
Choose a prohibited c-clique on the failing graph. It uses a differing old
edge because all new contacts agree. It uses at least one new site because
both current graphs are legal. Let D be its old part and t the number of
new sites. Then |D| + t = r_c and t is in the stated range. Discard all
other new sites and retain the induced order. Both reference parents still
permit this block, and the passing graph still accepts it. It exposes D.
No such exposure can pass on the other side: D is already a c-clique there.
This contradicts equality. The same argument gives one-way inclusion.

For a specified pair it suffices to check each old c-clique present on only
one side, at t = r_c - |D|, for exposure on the opposite side. Only cliques
containing a changed left contact can matter. This reduction uses closure
of permitted tests under deletion. It need not hold for a prescribed list
of histories without this closure.

Stable equality persists under any common permitted prefix with its right
assignment fixed: each suffix test is the original test with that prefix
prepended. Conversely, any relation that implies current partner equality
and persists under every such addition implies stable equality by induction
on the history. Thus this is the coarsest stable refinement of current
partner equality. It does not recover the left contact assignment.

## Why unrestricted tables can separate too much [3,4]

Take sites 0,1,2,3,4,5 in order, no extra marks. The old sites are 0,1,2,3,4;
site 5 is the left proposal. The right side is empty. With 5 included the Y
edges on G are 13,23,04,34,25. H also has 01. Both are legal. The fresh z
joins 0,1 in Y and 2,3,4 in N. Both choices for 5z pass on G and reject on H.

| 5z | All legal next Y sets on G with z | Permitted next Y sets |
|---|---|---|
| N | 145 | 145 |
| Y | 145, 012 | 145 |

Strings denote sets of labels. The separating row 012 would make a Y
triangle on 01 on H even without z. No N-linked double is legal on either
augmented G. Under [3,4] every distinguishing clique therefore reduces to
one row: two new sites would have to form an N-linked double. The permitted
languages agree, although the unrestricted languages differ. In particular,
unrestricted equality is sufficient but not necessary. This also shows
that even stable partner equality does not imply equality of marked states.

## Verification and scope

[check_partner_future.py](check_partner_future.py) checks the first extension
and the second example's complete row and N-linked double tests.
[PartnerFuture.agda](PartnerFuture.agda) proves preservation by restriction
of tests and the exposure inclusion criterion given separation and decidable
acceptance. The clique extraction, the reference-parent restriction and the
coarsest-relation argument above are mathematical proofs, not Agda theorems.
No reversible move is proposed. R(F(s))=s is unverified. F(R(t))=t is
unverified.

**Follow-up:** [Partner update](partner_update.md) gives a direct update
from the restricted tables without recovery of the private assignment.
