# Common cliques at the end of construction

**Question:** Can hidden contacts and new sites use the same certificate
structure? Which contacts must be available when no further addition is
legal?

**Answer:** In a child that admits no further addition, every site belongs
to two cliques, one of each color, each one site short of the prohibited
order. Neither clique uses a hidden pair. The cliques through the site meet
only at that site. This applies to all old sites and all new sites in the
same child. It gives a test for the number of other new sites that each
incoming row must use. It does not assume a partition of the parent.

## 1. State and scope

Use the [contact language](contact_language.md). The prohibited orders for
c and e are b and a. Keep the rule, order, labels and marks fixed. The n old
sites have h independently hidden pairs P. All assignments on P are legal,
agree elsewhere and give identical legality answers to all experiments,
including fully specified labeled plan tests. A common contact is a pair
outside P. Common does not mean that a later toggle must fail.

Take a common legal plan for t new sites W. Write N = n+t. Require that
one child admit no further addition. Then all children of this plan admit
no further addition. Otherwise append the successful row to the plan and
test it against the original assignments. This separates two assignments.
In particular the requirement holds for every plan of maximum length at
this parent. It also holds for shorter plans that cannot continue. We do
not assume that such a plan has maximum length. No preliminary toggles are
necessary.

## 2. The copy test

Fix any site x of the child. Use the assignment with all P colored e.
Propose a fresh labeled site x' with exactly the same contacts as x to all
sites other than x. Give xx' color c. This specifies a complete row. A
prohibited clique containing x' but not x would already exist with x in
place of x'. Thus a refusal requires a prohibited c clique containing both
x and x'. Removing x' gives a c clique of order b-1 through x. Every pair
of this clique is outside P, because the assignment gave P color e.

Use the assignment with all P colored c and give xx' color e in the copy
test. The same argument gives an e clique of order a-1 through x outside P.
The two proposed rows need not be identical. The resulting cliques hold
**together in every child** because all their contacts are common. If they
shared a second site, its contact to x would need both colors.

The tests use specified hypotheses, not an observation of a source color.
The new site does not take the label or marks of x. A failed copy test is
a refusal of an addition, not necessarily a refusal of an old toggle. In
particular the two cliques minus x need not certify any refused old pair.
This distinction matters for the [joint refusal test](profile_joint_refusals.md).

## 3. Restrictions on hidden contacts

Let deg_P(x) count hidden contacts at x, zero for a new site. The two
cliques require b-2 and a-2 distinct common neighbors. Thus

    deg_P(x) <= N-a-b+3,      2h <= n(N-a-b+3).

For the second inequality sum over the n old sites. It counts each hidden
pair twice. At N = a+b-3 no contact can be hidden. At N = a+b-2 hidden
pairs must be disjoint. These are necessary conditions for a child with
no further addition, not bounds on an arbitrary intermediate child.

Select one such clique per site per color. Let L_c and L_e be the numbers
of distinct selected cliques. A c clique and an e clique intersect in at
most one site. The ordered pair of choices identifies its site. Therefore

    L_c L_e >= N.

The endpoints of a hidden pair must differ in both choices. These counts
are for cliques of orders b-1 and a-1, not the numbers of certificates for
refused toggles in the earlier product law.

## 4. Which new sites must help one another?

Fix a new site x. From its row to the old sites alone, compute k_c(x):
the largest order of a c clique on old sites with common internal contacts
and c contacts to x. Allow the empty clique. Define k_e(x) likewise. Set

    f_c(x) = b-2-k_c(x),     f_e(x) = a-2-k_e(x).

Legality makes both numbers nonnegative. These numbers concern the old
part of a specified row. They are not the numerical residuals of old
cliques, and they do not give extension height.

The common c clique through x from section 2 uses at most k_c(x) old sites.
Thus **at least f_c(x) other new sites must form a c clique with x**.
The corresponding e clique requires at least f_e(x) other new sites.
The two sets are disjoint. In particular

    f_c(x) + f_e(x) <= t-1.

There is also a simultaneous test. Let ds(x) be the degree of x in color
s among the new sites, for s = c or e. Then

    f_c(x) <= dc(x) <= t-1-f_e(x).

For any subset Z of W, each internal pair of Z can supply two incidences
of one color and each pair from Z to W minus Z supplies at most one.
More precisely, for disjoint subsets X,Y of W,

    sum_{x in X} f_c(x) + sum_{y in Y} f_e(y)
        <= (|X|+|Y|)(t-1) - |X||Y|.

Each pair between X and Y can supply at most one of the two requested
incidences, not both. The test needs only the old rows, before choosing
colors between the new sites. It is necessary, not sufficient. For example,
if t=3 and all three rows have f_c=f_e=1, each site would need exactly one
c neighbor in W. The sum of the c degrees would be three, which is odd.
No such three rows can end construction together. This is a conditional
example of the test, not a claim that a particular parent has such rows.

Two direct consequences clarify the role of the parent:

- For t=1 the row must see a common old c clique of order b-2 and a common
  old e clique of order a-2 in their respective colors. If either is absent,
  the copy test gives another legal addition in one assignment and hence
  the specified longer plan works in all assignments.
- For t=2 the pair of new sites has just one color. In the other color both
  rows must obtain their entire required cliques from the parent.

## 5. An old certificate can also serve new sites

Fix an old common c clique D of order b-2. Let S be all old sites outside
D with common c contacts to D. Let T be the new sites with c to D. Every
pair in S union T must be e outside P: in the assignment with P all c,
any other pair would complete a prohibited clique with D. Consequently

    |T| <= a-1-|S|.

This applies to any common legal plan, even before the last addition. If D
already certifies an old refusal, |S| >= 2. Each new site using D must have
e contacts to every old site it serves and to every other new user. If an
old common e clique E of order a-2 serves an old site also served by D,
no new site can use both D and E: its contact to that old site would need
both colors. Nor can it use both if D and E intersect. These are necessary
compatibility tests, not an assertion that all remaining choices work.

In particular a final single row (t=1) must use two disjoint old cliques
whose served groups are disjoint and each have room for one more site.
For larger plans section 4 explains why counting old cliques alone can
miss a possible completion: new sites can supply part of each other's
required cliques.

## 6. Recovery

A read-only plan test leaves the full state unchanged for either answer.
The forward and reverse maps are the identity, so R(F(s))=s and F(R(t))=t.
For an actual accepted addition the source includes the chosen legal row,
label and marks. The target is the ordered child with that last site.
Read the last site's row and data and remove it. This recovers the exact
source, so R(F(s))=s. Conversely append the recovered row and data to the
prefix. This recovers the exact child, so F(R(t))=t. Undo the additions in
reverse order. A refusal is the identity. No original site is removed.
The rule, labels, marks, order and all unaffected contacts are preserved.
The assignment comparisons and clique selections are not moves. These are
mathematical proofs in prose, not Agda theorems.

**Unanswered:** Do the common cliques through the hidden endpoints restrict
how many new sites can supply one another's missing contacts as the rule
varies? The copy test gives necessary conditions for stopping. It does not
bound the maximum length of a common plan independently of the rule.
