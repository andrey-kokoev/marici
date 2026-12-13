# What can reversible single-contact tests recover?

**Question:** Can we recover all labeled contacts from addition tests and
legal reversible changes of one pair, without deleting any old site?

**Answer:** No. Under [4,4] two distinct labeled parents admit the same
unique addition. In either parent, and after the addition, every change of
one contact is illegal. This remains a counterexample if the observer can
ask which changes are legal. It does not cover simultaneous recoloring of
several pairs, direct inspection of a pair, or restriction to old subsets.

## Observation rule

Fix the rule, ordered sites and marks. A probe specifies a pair to toggle
(Y to N or N to Y), and reports whether the result is legal. It does not
report the old color. A legal toggle may be performed and undone. An
addition test specifies all rows and mutual colors of a plan and reports
acceptance. It need not append the sites. Compare answers with the same
labels, not up to a permutation. The example also works if the observer can
ask whether a specified direction of change is legal, with a wrong source
color and an illegal target both returning no.

## A general criterion when changes are possible

For a parent G let C(G) consist of the sets D of pairs that can be toggled
an odd number of times along some legal sequence starting at G. Include
the empty set. Write G xor D for the resulting graph. Only the net set D
matters for the result, not for legality of the route.

For experiments with toggles and read-only addition tests, two parents
are indistinguishable exactly when both conditions hold:

1. C(G) = C(H).
2. For each D in that common family, G xor D and H xor D accept the same
   addition plans. The [hierarchy test](profile_hierarchy.md) suffices.

Necessity: replay any legal sequence on the other parent. The first refusal
would distinguish them. Thus every reachable D on either side is reachable
on both by the same route. Test any plan there and undo the route.
Sufficiency: at D a toggle of pair p is legal exactly when the symmetric
difference of D and {p} belongs to C(G). Membership ensures that the target
is legal; the source is already reachable. Thus every next answer agrees,
even for choices that depend on earlier answers. This criterion separates
knowledge of permitted changes from knowledge of construction after a change.
It does not require an observer to know the original colors.

## Can the permitted changes themselves distinguish parents?

Yes. Use the six-site [recoloring example](profile_recolor.md) under [4,3].
The N pairs are af,fe,eb,cd in G and ae,ef,fb,cd in H. All addition plans
agree initially. Change ac from Y to N. This is legal on both sides: a and
c have no common N neighbor. Now test cf from Y to N. In G the common N
neighbor a blocks it. In H the N neighbors of c are a,d and those of f are
e,b, so it is legal. Neither change to N can create a Y four-clique. Undo
ac after the test. Thus the first condition can fail even with identical
initial futures. This test does not need an addition.

## Two distinct parents with the same answers

On the residues modulo 17 let P give ij color Y when i-j is in

    S = {1,2,4,8,9,13,15,16},

and N otherwise. S is the group of nonzero squares and contains -1.
Translation and multiplication by a square preserve colors. Multiplication
by a nonsquare exchanges the colors, which preserves the rule [4,4]. Thus
we can check a pair by sending it to 0,1, exchanging the names of both
colors in the proof if necessary. This normalization is not an experimental
move.

**Legality.** The common Y neighbors of 0,1 are 2,9,16. Their pair
differences are 7 or 14 up to sign, all N. No Y four-clique contains 0,1.
Normalization excludes both colors of four-clique anywhere in P.

**No legal toggle, even after removal of any one site.** The common N
neighbors of 0,1 are 6,7,11,12. Both 6,11 and 7,12 are N pairs. Changing
0,1 to N therefore creates two N four-cliques whose only common sites are
0,1. Removing any one other site leaves at least one witness. Normalize
each retained pair to obtain the claim for every toggle.

**The addition is forced.** In any legal [4,4] graph each site has at most
eight neighbors of each color. To see this, nine Y neighbors would induce
a triangle-free Y graph with no independent four-set. In such a graph each
Y degree is at most three (its neighbors are independent) and at least three
(otherwise six nonneighbors contain a triangle or an independent triple;
the latter joins the site). The six-site fact follows by taking three
same-color neighbors of one site and checking their internal pairs. Nine
degrees of three have odd sum, impossible. Exchange colors for N.
Consequently a legal graph of order 17 has all degrees 8 in each color,
and order 18 is impossible.

Take G to be P without 0, ordered 1 through 16. Its only legal row restores
Y precisely on S: each old site must recover its missing degree in the
correct color. This row works by legality of P. No longer plan passes.
Define H on the **same fixed labels** by interchanging 1 and 2 in the
contact assignment only. Keep order and marks, including the labels 1,2,4.
The pair 1,4 is N in G and Y in H. Yet 1 and 2 both belong to S. Hence H
has exactly the same forced row. Both C families contain only the empty set.
The parents are isomorphic, but they are not the same marked state.

Even if actual additions and toggles can alternate, the only addition
restores a copy of P with no legal toggle or further addition. Undoing it
returns to the same parent. The two states thus give identical transcripts
while differing on a marked pair. The removal of 0 defines the examples;
it is not a permitted probe during the experiment.

## Recovery checks and evidence

For a fixed labeled pair, take the full legal marked states for which the
toggle is legal as both source and target. F and R toggle the same pair.
R(F(s)) = s because the original color returns and every other datum is
unchanged. F(R(t)) = t by the same two toggles starting at the target.
For a sequence undo the toggles in reverse order. A refused probe is not
a move. For an ordered addition the source includes the chosen legal row;
reading the last row and removing its site recovers that source. Appending
the row to the prefix of any admitted target recovers the target with all
contacts, order and marks, as in [Contact.agda](Contact.agda).

No map from transcripts to states can recover both G and H. A section that
merely reproduces a transcript is not specified; that opposite round trip
is unverified. A finite check found no legal toggle and only the displayed
row on G. The arguments above prove the claims without that check. These
are prose deductions, not new Agda theorems.

**Unanswered:** Can indistinguishability persist when a differing pair can
itself be toggled along a common legal route? This question uses undirected
toggle answers, not a readout of the original color.
