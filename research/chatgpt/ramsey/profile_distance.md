# When other sites expose a hidden contact

**Question:** Can we increase the number of hidden contacts and the extension
height by combining copies of a smaller example?

**Answer:** A uniform color between two or more copies always exposes the
contacts inside each copy if each tested contact admits both colors. If the
total order is too small, the observer can use a plan test. A distance test gives a
related obstruction when the contacts between copies have both colors.
Neither result settles joint unboundedness over varying rules.

## Scope

Fix a rule, ordered sites, labels and marks. Compare two legal states that
differ only on the marked pair p = uv. Use the undirected single-pair
[toggle](profile_toggle.md). The observer sees success or refusal, not the
source color. No original site can be deleted. The distance test uses only toggles of old pairs. The uniform-cut test
also permits fully specified plans. Both apply when actual additions are
permitted.

Choose either color c. Write b for its prohibited order. Write G for the
state with p of the other color and H for the state with p of color c.
All test sequences are specified from the two hypotheses, not by reading
unknown contacts. A c-step below is an undirected toggle on a pair other
than p whose common color just before the step is not c. It adds one edge
to the graph of c contacts. It cannot create a violation of the other color.

## Exact test for sequences of c-steps

There is a separating sequence of c-steps if and only if some set S of b
sites contains u and v and passes the following test:

In G give color c to every pair inside S except p. Leave all other contacts
unchanged. The result must be legal.

**Sufficiency.** Make just the required changes, in any order. Every prefix
is legal from G by inclusion of the c edges. From H a refusal must occur by
the last step, because S would be a c clique. The initial legality of H
ensures that at least one step is required.

**Necessity.** Stop at the first different answer. Only H can refuse, since
its c graph contains the one from G. Any new prohibited clique in H must
use p. Take its sites for S. Discard all changes outside S. The resulting
c graph on the G side is a subgraph of the successful result. No other-color
violation is possible because only c edges were added to G.

For an equivalent test using only original contacts, let D range over
nonempty c cliques outside S. Let L be the sites of S joined in c to all of
D. Require

    |D| + |L| - indicator({u,v} is contained in L) < b.

After the changes all pairs inside L except possibly p have color c. Thus
the left side is the largest size of a c clique with outside part D. Inside
S alone the missing pair already prevents a violation. This equivalence
covers sequences of c-steps only. It does not replace the general test for
sequences that use both colors or addition plans.

## A distance obstruction for arbitrary contact patterns

Measure distance in the graph of c contacts with p omitted. The distance
of a site from the pair is the smaller distance to u or v. Count a missing
path as infinite distance. Adding p does not change these distances.

**Claim.** If at least b-2 sites have distance at least four, then a sequence
of c-steps distinguishes G from H.

1. Select b-2 such sites. Propose c-steps to make them a clique. Stop at
   the first refusal, if any. These steps do not join any selected site to
   u or v. A new prohibited clique using a changed edge cannot use either
   endpoint of p. Thus both answers agree at this stage.
2. If all steps succeed, take the selected clique for Q. Otherwise, the
   refused pair has b-2 common c neighbors that form a c clique. Take those
   neighbors for Q. They already form a clique before the refused change.
   Each neighbor is either selected or had an original c edge to a selected
   site. Thus every member of Q had original distance at least three.
3. Give color c to all contacts from u and v to Q. These are all changes.
   In G no prohibited c clique can result. Such a new clique would use a
   contact from an endpoint to Q. It cannot contain both endpoints because
   p is not c. A site outside Q and the endpoints cannot be a common c
   neighbor of that endpoint and a member of Q: this would give an original
   path of length two. In fact the earlier changes touched only selected
   sites, none of which was adjacent in c to an endpoint. This leaves at
   most one endpoint and the b-2 sites of Q. In H the two endpoints and Q
   would form a prohibited clique. The answers must differ.

The refusal in step 2 needs no extra observation channel. Under the two
hypotheses the observer can calculate the common neighbors from the agreed
contacts and successful steps. The refused step makes no change. Equivalently,
choose the test sequence in advance and omit the common refusal.

If a c clique of size b-2 at distance at least three already exists, step 3
alone suffices. For b = 3 a single site at distance at least three suffices.
In this case there is no preliminary change.

## Consequences for construction

For a permanently hidden pair, in **each** color c at most b-3 sites can
lie outside distance three. This is necessary, not sufficient. The condition
holds after every common legal experiment. Otherwise append a separating
test to that experiment. It also holds after any legal construction by the
[simulation of additions](profile_live.md). In particular, at a given stage,
if d old sites are still outside distance three, at most b-3-d new sites can
also be outside that distance. Recalculate distances in the full state:
new sites can shorten old paths.

Suppose all contacts from a block to its complement have the other color.
For a pair inside the block, every site outside has infinite c distance.
Thus b-2 outside sites suffice to expose the pair, regardless of how the
block and its complement are colored internally.

## A uniform cut excludes hidden pairs on the smaller side

In fact the conclusion does not depend on the threshold if the block has
n sites and the complement has t >= n sites. The distance test handles
`t >= b-2`. Otherwise n <= t < b-2. Both sides now have fewer than b sites.

- If n+t >= b, make the whole block and a selected set of b-n outside sites
  into separate c cliques, except for p in G. Use only c-steps. Neither side
  is large enough to fail. All contacts across the cut still have the other
  color. Now join the two selected sets in color c. Any new c clique that
  crosses the cut can use only the selected sites. In G the missing pair p
  prevents a clique of order b. In H a refusal is inevitable.
- If n+t < b, give color c to every old pair except p. Both states pass
  because there are too few sites for a c violation. Test a plan that adds
  b-n-t sites with every new contact c. In H all b sites form a c clique.
  In G the missing pair prevents this, and no new clique of the other color
  is possible.

Consequently no internal changeable pair can stay hidden in two or more
equal-size copies with a uniform color between copies. This holds even if
the rule changes with the number of copies. The proof needs no assumption
that the parts are isomorphic. It also excludes a hidden pair in any block
of at most half the sites that has a uniform cut to the rest. It does not
exclude a pair across the cut or a pair inside the larger part.

## Restoration and scope of the proof

For each specified toggle, source and target are the full legal marked states
in which that toggle succeeds. F and R both toggle that pair. R(F(s)) = s
because the bit changes twice. F(R(t)) = t for the same reason from the
target. Both laws preserve all other colors, marks, labels, site order and
rule. A refusal is the identity in both directions. Undo the successful
steps in reverse order, not the refused step. For a fixed accepted word,
the target is its image and the two inverse laws follow by cancellation in
each order. Observing a refusal is not an inverse map to an unknown state.

If the test follows an addition, first undo the test. The source of the
addition includes its chosen legal row, label and marks. The target is the
ordered child. Reading the last row and removing that site recovers the
source. Appending the recovered data to the prefix recovers the target.
No original site is removed. These are prose proofs, not Agda theorems.

**Unanswered:** Over varying rules, can both the number of independently
hidden marked pairs and the extension height grow without bound in one
family? For a fixed rule, finite Ramsey theory bounds the total order.
The distance test constrains a proposed family but does not give a uniform
bound across rules.
