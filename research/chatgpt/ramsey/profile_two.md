# Three hidden contacts survive two successive additions

**Question:** Can three independently changeable contacts stay hidden when
two new sites can coexist?

**Answer:** Yes. Under [5,5] eight marked parents on 40 sites accept the
same two-site plan. All three contacts stay changeable and hidden after
either addition. No third site can be added, even after intervening changes.
The eight parents need not have the same number of N contacts.

## Inputs and tests

Use the undirected toggle and labeled plan tests of
[profile_live.md](profile_live.md). A toggle reports success or refusal,
not the source color. Keep all original labels, marks, sites and their order.
No probe reads an old contact directly or deletes an original site.

Use the first graph6 record of [r55_42some.g6](../../grothendieck/r55_42some.g6).
Edges are N. The [checker](check_profile_two.py) contains a copy of the record.
Use the 40 original labels in increasing order from 0 through 41 except 29
and 39. The omitted labels specify the input, not an experimental deletion.
Mark these three pairs and independently assign Y or N to each:

    (0,1)   (4,5)   (6,7)

Use the record on every other original pair. For the construction plan,
append labels 29 and 39 in that order. Use their recorded contacts to old
sites and Y between them. The checker verifies that the original 42-site
record contains no monochromatic five-clique. This proves that the plan
passes for the assignment with all three marked pairs Y. The argument below
extends this to all eight assignments and all later experiments.

## Fixed contacts give uniform tests

Set aside the three marked pairs and the 13 pairs listed as `OTHER` in the
checker. The remaining 388 Y pairs and 376 N pairs cannot change. For each
one, the checker finds three other old sites with all nine required contacts
of the opposite color fixed: three internal contacts and six to the ends.
Changing the pair would complete a prohibited five-clique. No first change
of a fixed contact is possible. The same witnesses persist after additions.
We do not assume that all 13 other pairs can change freely.

Encode a row by the sum of 2^i over old labels i with N contact. Every new
site must avoid a monochromatic five-clique with four fixed old sites (all
six internal contacts fixed). The checker assigns row bits in order. At the
last label of each fixed four-clique it rejects exactly the assignments that
give all four sites the clique color. This leaves just five candidate rows:

- A = 2674997992774, the row from label 29.
- B = 3684220768040, the row from label 39, and the three rows obtained by
  changing bit 31, bit 38, or both. Call the four rows the B family.

Test every unordered pair of candidate rows, including repetitions. For
mutual color c, reject a pair if the sites with color c to both rows contain
a fixed triangle of color c. The only survivors have **one A row, one row
from the B family, and mutual Y**. These are necessary tests. The argument
does not require every survivor to pass in a particular parent.

Three new sites cannot coexist. Among any three candidate rows two belong
to the same group, and that pair fails in either mutual color. The bound
holds in every reachable state because it uses only fixed contacts.

## Why the three marked contacts stay hidden

For each color c, allow all 16 pairs set aside above to have color c at
once. This gives an upper bound on the possible old contacts of that color,
not a claim that the resulting assignment is legal. For a marked pair uv,
consider its common old neighbors of color c in this upper bound.

- With no new site, a prohibited clique through uv needs a triangle among
  those neighbors. The checker excludes it for each color and marked pair.
- With one new site, its row must give c to u and v. Among the common old
  neighbors that also get c from this row, the checker excludes even one
  pair of color c. This covers all five candidate rows.
- With two new sites, c must be Y. For every surviving row pair and every
  marked pair, at least one of the four contacts between the pairs is N.
  Thus the two new sites cannot both belong to a Y clique through uv.

This proves that in any legal reachable state all eight assignments of the
three contacts are legal. In particular the two-site plan above works for
each input. If a proposed operation succeeds on one side, its result still
has all the fixed contacts. Changing the three marked colors to those of
the other result preserves legality by the same argument. Reversing the
roles gives the converse. Induction proves identical transcripts, including
adaptive tests and changes involving the added sites. All three marked
pairs remain individually changeable. No claim of exactly eight states per
observation class is needed.

## A general relation between construction and hidden contacts

Suppose all assignments of h marked contacts give legal parents with the
same answers to every toggle sequence and every labeled plan test after
such a sequence. Let a common legal plan append j sites. The extended
states still have all h independently hidden contacts, even if the observer
can change contacts involving new sites.

Indeed, a distinguishing experiment on the extended states could be prefixed
by the common plan. The [simulation argument](profile_live.md) converts it
to an experiment on the original states. This contradicts the hypothesis.
At any common later state the same operations preserve all differences on
the h pairs. Thus every assignment still occurs, so each of the h toggles
is still legal. For a fixed rule, if H(n,j) denotes the maximum such h for
n-site parents admitting j simultaneous new sites, then whenever the source
family exists,

    H(n + t, j - t) >= H(n, j)   for 0 <= t <= j.

Take the first t sites of a witnessing plan. This bound follows a legal
construction; it does not compare different rules or give a sharp maximum.
For [5,5] the certificate gives H(40,2), H(41,1) and H(42,0) all at least 3.

## Recovery and verification

For each pair the source and target are full ordered marked legal states
whose toggle of that pair is legal. F and R toggle the same pair. R(F(s))=s
and F(R(t))=t because the bit changes twice and all other data stay fixed.
For each ordered addition, include the chosen legal row, label and marks in
the source. Reading the last row and removing its site recovers that input.
Appending the recovered data to the prefix recovers the target. Undo later
changes first and undo additions in reverse order. Neither round trip
requires deleting an original site. Observation alone cannot recover the
eight different inputs. No section for the opposite round trip on all
observation classes is specified or verified.

Run `python -B check_profile_two.py` in this directory. The finite certificate
uses only the Python standard library. The general argument is a prose proof,
not an Agda theorem. No catalogue completeness or Ramsey upper bound is used.

**Unanswered:** Can the same three independent hidden contacts coexist with
three successive additions under a single fixed rule?
