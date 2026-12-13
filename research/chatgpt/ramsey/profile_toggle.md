# A contact can change without revealing its original color

**Question:** Can a differing pair itself admit a legal toggle and still
remain hidden from every reversible single-pair experiment and addition test?

**Answer:** Yes. A pair can be free to change throughout a component without
its color affecting any answer. But even when all toggle sequences agree and
all initial plans agree, the combination of a toggle and a plan can separate
two states. The two checks below distinguish these possibilities.

## General rule for one differing pair

Use the [observation rule](profile_recovery.md). Fix the rule, ordered sites,
labels and marks. A toggle reports success or refusal, not the old color.
An addition probe tests a fully specified plan without changing the parent.
No restriction to old subsets is permitted. Let p be a marked pair, G a legal
state and H the result of toggling p legally. Write K+p for the toggle of
p in K, not for an addition of a site. The component consists of all states
reachable from G by legal toggles. It also contains H.

The following conditions together are necessary and sufficient for G and H
to give identical answers to every such experiment:

1. At every K in the component the toggle of p is legal.
2. At every such K the states K and K+p accept exactly the same plans.

**Necessity.** Follow any legal path from G to K. If it is also legal from
H, it ends at K+p because the same toggles preserve the single difference.
Any earlier refusal separates the parents. Thus K+p must be legal, and a
plan that separates these endpoints would separate the parents as well.

**Sufficiency.** If a step from K to L is legal, so is the same step from
K+p to L+p by condition 1. Conversely, a legal step from K+p to L+p makes
L+p reachable, so condition 1 gives legality of L. Thus condition 1 alone
is equivalent to agreement on all toggle sequences. Condition 2 gives the
same plan answers after each sequence. This also proves the result for
adaptive choices. By the [hierarchy rule](profile_hierarchy.md) only the
specified monochromatic subplans need to be compared.

Equivalently, remove the steps labeled p from the component. The two parts
with opposite colors at p are connected copies: project any path onto one
color by omitting its p steps, using condition 1. The p steps join matching
states. To hide the color, the construction answers must also agree at each
matched pair. This is a structural test, not a bound on component size.

## A changeable but hidden contact

Use [7,3] and record 1 (zero-based) of
[the 22-site file](pauli-realization-catalogues/r37_22.g6). Graph6 edges
are N, every other pair is Y. Keep sites 0 through 21 in order. Mark
p=(0,1). Its initial color is Y. Compare this parent with the one obtained
by changing just p to N.

The checker verifies legality of both parents, that p is the only legal
toggle in either parent, and that neither admits a row. Thus the component
has exactly these two states. Every successful change exchanges them. Every
nonempty plan fails by restriction to its first row. Both conditions hold.
This also covers interleaving actual additions: none can start. If a probe
can request a specific direction and report success only for that direction,
a legal change reveals its source color. This example needs an undirected
toggle, not a directed write.

## A changeable contact exposed by combining tests

Use [5,5] and record 39 (zero-based) of
[the 42-site file](../../grothendieck/r55_42some.g6), with graph6 edges N.
Define G by omitting 15 and retaining every other label in its original
order. This defines the parent and is not a probe. Mark p=(17,40) and
q=(25,39). Both are N in G. Let H=G+p.

The checker follows all reachable changes other than p, checking each state
with both colors at p. It finds 72 matched pairs. At every pair the legal
toggles agree and include p. Thus no sequence of toggle answers can separate
G and H. Both initially admit precisely the rows 618410349490 and
618410349554, with bit i set for N at old label i. Neither permits two
additions, including repeated rows. Hence all initial plans agree.

Now toggle q in both states and test the row 582748474302. It passes from
G+q and fails from H+q. Before the change the row gives N to 3,7,25,39,
an N four-clique in both parents. Changing q to Y removes this obstruction.
In H+q, the row gives Y to 6,12,17,40, a Y four-clique because p is Y.
In G+q that clique is absent and the full row check passes. Thus condition
2 cannot be replaced by testing only the initial pair. The probe does not
append a site. Undo q to restore either input.

## Verification and recovery

Run in this directory:

    uv run --no-project --with python-sat python -B check_profile_toggle.py

The [checker](check_profile_toggle.py) checks the two specific witnesses,
not catalogue completeness. It excludes prohibited cliques, tests toggles
by common cliques of order r_c-2, and uses clauses for each old clique of
order r_c-1 to enumerate the legal rows on the specified parents. For each
ordered pair of legal rows it checks that both mutual colors are blocked.
For the live component the traversal records the parity of all changes
except p. Each p step stays within the checked pair; every other allowed
step is queued. These are finite computational results, not Agda theorems.
The two-condition criterion is a separate mathematical argument.

For each marked pair take as source and target the full ordered marked
legal states whose toggle at that pair is legal. F and R toggle the same
pair. R(F(s)) = s: the original bit returns and every other contact, label,
mark, order and rule is unchanged. F(R(t)) = t: the same two changes restore
the target exactly. Apply these laws at each step and reverse the order to
undo a route. Refusals and plan tests leave the state unchanged. The 22-site
pair rules out recovery of both inputs from their identical transcripts;
no section for the opposite round trip is specified or verified.

**Unanswered:** Can both conditions hold with a nonempty family of legal
incoming rows? The 41-site pair shows why checking only the two initial
row families and the full toggle component does not answer this question.
