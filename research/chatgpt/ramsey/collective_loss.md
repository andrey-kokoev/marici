# A minimal loss that requires different observations

**Question:** Must some observation work after every one-site deletion from
 a minimal loss? **Answer:** No. Even the direction of the test can have to
change. The example uses one differing old contact and a nonterminal result.

## General restriction on a single template

Use the [minimal loss criterion](observation_repair.md). Fix the rule, ordered
labels, marks and all proposed contacts. On a common legal losing selection S,
let C_t be the sites i for which template t works on S minus i. Each template
has an active support. Then

    C_t = intersection of the active supports of t at S.

Indeed, deletion of i disables exactly those active supports containing i.
No inactive support becomes active. Each support is a subset of a prohibited
clique and thus monochromatic. Removing witness sites, including identified
proposals, does not change this fact. So C_t is monochromatic, even when
different supports of t have different colors. This applies to **all**
templates, not just the tests used to establish minimality.

A loss is minimal exactly when the C_t cover S. Thus a mixed-color minimal
loss cannot have one template that certifies all deletions. More generally,
any such certificate cover refines a cover by monochromatic subsets: replace
each C_t by any one active support of t. This is a necessary condition, not
a realization theorem for monochromatic covers.

## Change which sites count as proposals

Use two of the final graphs of [construction memory](construction_memory.md),
but retain only 0 and 2 as the ordered old sites. Under [3,4], let G have
02=N and H have 02=Y. Propose P={1,3,4,5} in this order. The Y contacts
incident to proposals are 01,13,23,04,15,25. All others are N. Keep labels
and the induced order under deletion. There are no extra marks.

Both full graphs are legal. In H the common Y neighbors of 0 and 2 are
empty, so 02 creates no triangle. The remaining Y edges form a bipartite
graph with parts {0,3,5} and {1,2,4}. In G the three disjoint Y pairs
04,13,25 exclude an N four-clique; changing 02 to Y cannot create one.
All subsets therefore pass the structural test.

## Why the complete languages agree at P

A prohibited clique that distinguishes the graphs must use 02. No other
contact differs. It must use a fresh site because both full graphs are legal.

* **G passes, H fails.** A fresh z must join 0 and 2 in Y. To avoid Y
  triangles in G it must join 1,4 in N because of 01,04 and 3,5 in N
  because of 23,25. Now 345z is an N four-clique. This argument needs only
  proposals 3,4,5.
* **H passes, G fails.** A prohibited N four-clique uses 02. No proposal
  joins both in N. Thus two fresh N-linked sites x,y must each join 0,2 in
  N. Each must join 3 or 5 in Y to avoid an N four-clique with 035. Since
  13 and 15 are Y, each must join 1 in N. Now 12xy is an N four-clique
  even in H. This argument needs only proposals 1,3,5.

These arguments apply to any suffix length. In particular, the first test
is impossible without deleting a member of 345, and the second without
deleting a member of 135. Their joint failure does not require termination:
a fresh row with Y set {3,4} passes on both full graphs.

## Why each proposal is necessary

* Delete any one of 3,4,5. Use a fresh row z with Y set {0,2}. On G its
  only obstruction before deletion was 345z. On H the triangle 02z remains.
* Delete 1. Use N-linked x,y with Y sets {3,4} and {5}, respectively. On H
  the only obstructions before deletion were 124y and 12xy (both contacts
  to 1 are N). On G the N four-clique 02xy remains.

Thus every one-site deletion restores a distinction. For a smaller selection
append the missing proposals up to one of these deletions and then use its
test. This proves minimality for complete languages. No test that reuses a
proposal is excluded: none can join both endpoints of 02 in the required
color in either direction.

The two templates certify {3,4,5} and {1} respectively. One cannot suffice:
13 is Y and 34 is N. In fact deletion of 1 requires the second direction,
whereas deletion of 4 requires the first. Therefore both directions, not
just different cross-contact assignments, are necessary.

The structural complex is the full simplex on P. The preservation complex
is its boundary. In exterior face notation the latter has the single minimal
relation e1 e3 e4 e5 = 0. No single prohibited clique can supply this support.
The minimal repairs are the four singleton omissions.

## Checks and scope

[ObservationRepair.agda](ObservationRepair.agda) proves `certificateShape`
and `noSingle` for supports in any downward-closed family. The clique
application and the example above are mathematical deductions.
[check_collective_loss.py](check_collective_loss.py) checks legality, both
witnesses and equality of the row and N-linked double signatures. This checks
a specified example, not a classification. Neither marked-state round trip
is verified; deletion here compares choices, not a proposed reversible move.

**Follow-up:** [Directed loss](directed_loss.md) proves that different
templates can be necessary even for one direction and one fixed old block.
