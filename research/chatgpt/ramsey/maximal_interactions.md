# Which sets of contacts give maximal interactions?

Fix a rule and a legal ordered parent G. Let L be the pass indicator of
an incoming row. Encode each contact by a bit. All sums are modulo two.
A nonempty set I is maximal if its coefficient in M L is one and all
strict supersets have coefficient zero. This means maximal by inclusion,
not largest by size. M is the [subset transform](difference_growth.md).

## A test on the contacts

Fix any assignment w outside I. Let P_I(w) be the parity of the number of
ways to fill I so the row passes. Then

    I is maximal  iff  P_I(w) = 1 for every w.

The coefficient of J in M P_I is exactly the coefficient of I union J in
M L, for J disjoint from I. Both sums range over the same settings. Thus
maximality says M P_I is one at the empty set and zero elsewhere. Invert M.
[MaximalInteraction.agda](MaximalInteraction.agda) proves the coefficient
identity (`restrict`) and both implications (`maximal`, `odd`) for all
Boolean tables. The following applications to contact data are deductions.

A change of reference row just permutes the settings inside I and the
outside assignments. Neither changes this test. Complementing all outputs
also preserves it for nonempty I, since there are an even number of
settings. This explains dual invariance without a coefficient calculation.

## Necessary contact conditions are not sufficient

Every maximal I meets every prohibited boundary clique. Otherwise fix
that clique outside I to its own color. No completion passes. Also every
site in I must occur in some boundary clique. Otherwise its two settings
cancel. Hitting all cliques is not sufficient. For rule [3,3] with a
single Y edge, fixing one end to N leaves both settings of the other end
legal. Only the full pair is maximal. The singleton hits the boundary
clique and allows a completion at every outside setting, but fails parity.

For comparison, an independent nonempty face at one fixed outside setting
has every completion legal, so its parity is zero. No such face can contain
a maximal support. Conversely, not every forbidden set contains a maximal
support: in the same example changing just one entry from YN to YY fails.
Changing the parent edge to N keeps the maximal pair but exchanges which
single flip fails at YN. Thus maximal supports cannot recover dependence.

## Compute from boundary cliques, without a row table

A boundary clique Q of color c contributes the indicator of the requirement
that all sites of Q take c. L is the product of one plus each indicator.
Expand it. A collection of requirements that forces both colors at a site
contributes zero. Each compatible collection forces a partial coloring.
When summing over I, its term cancels unless the forced sites cover I.
Otherwise exactly one filling survives if the outside colors agree with w.
Hence P_I(w) counts, modulo two, compatible collections covering I whose
outside requirements agree with w. Include the empty collection.

One can avoid enumerating w as well. Encode Y by one. For each compatible
collection let A and B be its forced Y and N sets. Its polynomial is

    product(i in A) y_i  times  product(i in B) (1 + y_i).

Toggle the coefficient of every support T with A contained in T contained
in A union B. After all collections, retain maximal nonempty supports of
odd parity. This is an exact alternative, not a complexity improvement.

## Evolution under a chosen addition x

Write E_c = L Δ_c for the newly excluded rows at mutual color c. For I on
old sites put P = parity_I(L) and Q_c = parity_I(E_c), as functions of w.
For the child with new direction p the same criterion gives

    I maximal in child       iff  P + Q_Y = P + Q_N = constant one.
    I union {p} maximal      iff  Q_Y + Q_N = constant one.

The first test checks both outside settings of p. The second sums them,
so the old term cancels. An old maximal I survives exactly when both losses
are even at every outside setting. The test for I union {p} also applies
when I is empty. It does not require I to be maximal in the parent.

Old maximal supports alone cannot determine this update. Under [4,4] take
two old sites joined by Y or by N. All rows pass on both parents. Add the
same all-Y row. Only the first child has a boundary triangle. It excludes
exactly the all-Y row, so its full triple is maximal. The other child has
no nonempty support. The missing information is in the losses.
