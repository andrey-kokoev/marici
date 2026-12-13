# A reversible change can separate parents with identical futures

**Question:** If two parents accept exactly the same addition plans, do
both still give the same answers after the same legal recoloring?

**Answer:** No. One common recoloring can separate the one-row tests even
when both parents permit two further sites before the change. No site,
label, mark or rule needs to change.

## Why a contact can stay hidden

Fix the rule, ordered sites and marks. Compare legal parents G and H on
these sites. Let E be their common family of legal one-site rows. For each
old pair uv whose color differs, suppose every row in E gives u and v
opposite colors. Then G and H accept exactly the same finite plans.

Indeed, if a plan contains a site whose old row is not in E, restriction to
that site and the parent rejects it in both. Otherwise a prohibited clique
that occurs only on one side must contain a differing old pair and at least
one new site. The new site gives opposite colors to that pair, which is
impossible in a monochromatic clique. This is a sufficient condition, not a
claim of necessity. It works for arbitrary mutual colors and repeated rows.

## A family with legal additions

Use [h+1,3] for any h >= 3. Fix the order a,b,e,f,c,d followed by h-3
additional disjoint pairs in a fixed order. Write M for the h-2 pairs
including cd. Keep the labels and mark c,d,f in both parents. Specify N
pairs as follows. All other contacts are Y.

- G: af, fe, eb and M.
- H: ae, ef, fb and M.

The N graph is a four-site path and separate pairs. Neither parent contains
an N triangle. Each largest Y clique takes two sites from the path and one
from each pair. Its order is h. The path choices in G are ab, ae, bf; in H
they are ab, af, be.

Write X for the old sites with N contact to a new site. To avoid an N
triangle X takes at most one site from each pair in M. Thus each pair has
a site outside X. To meet every Y clique of order h, X must therefore meet
every listed path choice. It must contain a or b to meet ab. In G, choosing
a excludes f and forces b to meet bf. Choosing b excludes e and forces a
to meet ae. Exchange e and f for H. With a and b selected, neither e nor f
can be selected. Conversely these restrictions suffice.

Thus the legal rows in both parents have N set {a,b} plus at most one site
from each pair in M. Every differing pair joins {a,b} to {e,f}. The result
above proves agreement for **all** addition plans, not only equal counts.
The parents are related by a permutation, but the comparison uses the same
labels throughout.

For a legal two-site plan, select a,b in both N sets and opposite ends of
each pair in M for the two rows. Give the new pair color Y. The only old
sites with Y to both are e,f, which have mutual color N. They cannot supply
a Y clique of order h-1. This is not agreement due to saturation.

## Change one common contact and read one row

Recolor cf from Y to N in both parents. This cannot create a Y violation.
Before the change the only N neighbor of c is d, and df is Y. Thus the
change cannot create an N triangle either. The Y clique using ab and one
site of each pair in M persists.

Test the row with N set {a,d}, with Y at every other old site. It has no
N obstruction because ad is Y. A Y clique of order h avoiding a and d
would have to use c and one site from every additional pair, together with
a path choice avoiding a.

- In G the only such choice is bf. The new N contact cf excludes it.
  The row passes.
- In H the only such choice is be. It still works with c and one site of
  every additional pair. The row fails.

The recolored pair was not one of the differing pairs. It removed the
reason why every legal row had to give b and f opposite colors. In G the
new row gives both Y. In H the corresponding Y pair be still obstructs the
row. Equivalently, the test reads which of e and f has Y contact to b in
this family. Undo cf after reading the answer. Testing the row does not
append a site.

For h=3 no additional pairs are needed. The old N sets are ab, abc, abd.
After the change the witness against the row ad in H is the Y triple bce.
By the [grade-one criterion](profile_growth.md), the complete labeled
observations now differ. No assertion about merged incidence tables follows.

## Recovery and scope

The source class consists of full ordered marked legal states with cf Y for
which changing cf to N is legal. The target class consists of the states
with cf N for which changing cf to Y is legal. F changes just cf to N;
R changes just cf to Y. The marked pair is fixed, not selected on return.

- R(F(s)) = s: the source color Y is restored and no other pair, site,
  order, rule or mark changed.
- F(R(t)) = t: the target color N is restored with all other data unchanged.

The read is a predicate, not a state change. For any actual ordered addition
the source includes the chosen legal row. Reading the last row and removing
its site recovers the source; appending that row to the prefix recovers the
full target, including marks, as in [Contact.agda](Contact.agda).

In contrast, projection to addition answers has no left inverse on these
parents. No section is specified, so the other round trip is unverified.
Restriction already separates an earlier example in [LiveFutures.agda](LiveFutures.agda).
Here the state change itself has both inverse laws and retains all sites.
A finite comparison under [4,3] suggested the example. The argument for all
h is a prose proof independent of that search, not an Agda theorem.

**Unanswered:** If two parents agree on every addition plan after every
common legal sequence of reversible recolorings, which old contacts, if any,
can still differ? Distinguish agreement on common moves from agreement on
which moves are legal.
