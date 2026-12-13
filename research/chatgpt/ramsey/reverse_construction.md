# Derive contact constraints from required distinctions

Fix a set P of designs and a set D of pairs of parents with distinct original
languages. Each design is a specified construction legal on every reference
parent. The empty construction need not be an option. Use complete futures.
Write L(p) for the set of pairs merged by p, and B(d) for the designs that
merge pair d. These are the rows and columns of the same incidence table.

## Two inverse questions

* Fits(R) = {p in P : L(p) is disjoint from R}.
* Keeps(A) = {d in D : B(d) is disjoint from A}.

A is contained in Fits(R) iff R is contained in Keeps(A). Both maps reverse
inclusion. Applying them in succession gives a closure on either side. In
particular, adding every implied requirement does not change the feasible
designs. An inconsistent brief implies every requirement. Always exhibit a
feasible design before claiming that a value is forced.

[ReverseConstruction.agda](ReverseConstruction.agda) proves the polarity,
the equality of feasible sets before and after requirement closure, and the
exclusion criterion below. The constructive converse `uncover` takes a check
that returns either preservation of all requirements or a lost requirement.
It does not infer a witness merely from a negation.

## Force a property or describe its exact solution set

Let S be the designs with a desired property. For instance S can specify a
contact, a relation between contacts, or a complete row. A feasible R forces
S iff R intersects L(p) for every p outside S. To keep a particular p0 in S
available, restrict the choices of requirements to D minus L(p0). Therefore
some brief can select p0 alone iff each rival loses a distinction that p0
keeps. Distinct loss sets alone do not suffice: a rival that loses strictly
less will pass every brief p0 passes.

To obtain **exactly S**, every design in S must remain available. The largest
possible brief is Keeps(S). It succeeds iff

    for every p outside S, L(p) minus the union of L(q) over q in S is nonempty.

Necessity: any requirement that excludes p must be absent from all those
other loss sets. Sufficiency: impose Keeps(S). Equivalently, Fits(Keeps(S))
adds precisely those designs whose losses are covered by the union. These
set-theoretic deductions use ordinary classical logic.

Every subset of P is selectable iff each p has a private loss: a pair d with
B(d) = {p}. Necessity follows by selecting P minus {p}; sufficiency follows
by requiring the private losses of all unwanted designs. For a finite P this
also gives a direct construction of the brief. This is stronger than being
able to select each individual design alone.

## Two free contacts under [3,4]

On sites 0 through 4, specify Y edges as below, all others N. Add site 5.
Fix 25=Y and 35=45=N. Write x=05, y=15. Every choice passes on all seven
parents. The following four distinctions each exclude one different choice.

| Required pair | First parent's Y edges | Second parent's Y edges | Only merge (x,y) |
| --- | --- | --- | --- |
| dNN | 13,04 | 03,14 | N,N |
| dYN | 03,23,14 | 13,04,24 | Y,N |
| dNY | 13,23,04 | 03,14,24 | N,Y |
| dYY | 13,23,04 | 03,13,23,04 | Y,Y |

The first three merges are terminal. At the last merge the permitted rows
have Y sets {1,4}, {2,4}, {1,2,4}; no N-linked double passes. For this last
pair at (Y,N) the row sets also agree, but an N-linked double with Y sets
{2,4} and {1,5} passes only on the second parent. Row tests alone would
incorrectly discard (Y,N). The [3,4] signature is complete by the minimal
rejection argument in [signed recovery](signed_recovery.md).

Require dYN and dNY to impose x=y, with neither contact fixed. Require dNN
and dYY instead to impose x different from y. Any three requirements fix
both contacts, and all four are jointly inconsistent although each proper
subset has a solution. These are constraints on new contacts, not newly
observed differences between old parents. The choices of reference pairs,
the fixed contacts and the common legal domain stay the same throughout.

[check_reverse_construction.py](check_reverse_construction.py) checks the
common domain, private losses and all 16 solution sets. This example does
not show that independent copies can share a graph without interference.
