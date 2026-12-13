# Every finite reduced live incidence table has a legal cut

**Question:** Must a shared triple generate pair records? **Answer:** No.
The differences in the [cycle construction](profile_cycles.md) come from
that choice of cores. At grade one an empty core permits an exact realization
of any finite Boolean table, up to the reduction already required at a cut.

## The construction

Let M have p rows and q columns with p,q positive. Use n=p+q sites. Give each
row a left site and each column a right site. Set the contact between left i
and right j to N exactly when M[i,j]=1. Set all other contacts to Y.
Use [n+2,3], Y first, with target N and horizon one. Use ordinary bounds with
no extra reference restrictions. The rule may vary with the table size.

There is no N triangle in a bipartite graph. There are too few sites for a Y
clique of size n+2, even after one extension. A new site can take all contacts
in Y. The full Y neighbourhood is the unique maximal one. Its complement is
the **empty N core**. It is allowed and it is the only core. One occurrence
of this core is a count of one, not a count of zero.

A proposed N neighbourhood D is legal iff it contains no N edge. Otherwise
the new site completes an N triangle. This also follows from the ordinary
transfer. Add the final right site last. The parent has n-1 sites. Its Y
bounds at grades one and two allow all parent sites, since even n+1 sites
cannot reach the Y limit. The parent N bound at grade one allows exactly
the independent sets. The transfer preserves old N edges as prohibitions and
forbids each pair consisting of the last site and one of its N neighbours.
Every independent set extends by actual contacts. There are no other minimal
prohibitions.

At total zero no grade-one rule fires. With one occurrence of the empty core,
D union the core is D. Thus the complete minimal words are exactly

    ({left i, right j}, count 1)   for M[i,j]=1.

Read the count and all left bits. Leave all right bits unread. Every live
prefix has count one and a single left bit. Every live suffix has a single
right bit. Their decision is M[i,j]. Neither the empty suffix nor any other
auxiliary probe is live. There are no records from differences of rows.
The construction uses p+q sites and one count coordinate. It embeds a supplied
table; it is not a way to discover that table at a lower cost.

## Exact scope of the result

An arbitrary hypergraph gives the table with one row per hyperedge and one
column per vertex. The [joint reduction](profile_joint.md) drops zero rows
and columns and merges equal rows and equal columns. Consequently the exact
unweighted live tables are precisely the finite tables with distinct nonzero
rows and distinct nonzero columns, plus the empty live relation. For example,
a lone triple without private rows has three identical columns; no reduced
cut can preserve three separate names for them. This is a condition of
reduction, not a contact restriction. No closure under differences is needed.

To prescribe positive integer weights on a reduced table, copy each row i
exactly a_i times and each column j exactly b_j times **before** making the
sites. Reduction restores the given table with exactly these live weights.
The accepted count is sum of a_i b_j over its ones. Dead masses are not freely
specified: with p and q the expanded sizes and no zero rows or columns they
are 2^(p+1)-p and 2^q-q. Site cost is linear in the sums of the weights, not
in their binary lengths.

## A triple with no pairs

Use four left sites and three right sites, hence [9,3]. Take the rows

    100
    010
    001
    111

The three private rows distinguish the columns. The only shared row is the
triple. There are six accepted assignments and no shared pair. Each column
has support two. The three private rows force all three probes. The empty
answer pattern still identifies rejection.

## Consequence for minimum observations

Even with one core and grade one, the minimum probe problem includes set
cover. Take a finite set system covering u elements. Drop empty and duplicate
sets. Introduce one marker column m_i per element and one column per set.
Use two rows per element i:

    {m_i}
    {m_i} union {set columns containing i}.

These rows are nonzero and distinct. The markers are distinct from the set
columns because only markers occur on private rows. Apply the construction.
Rejection forces every marker. The markers distinguish different elements.
Within each pair the selected set columns must cover that element, and this
suffices. Thus the optimum is u plus the minimum cover size. This polynomial
reduction gives NP-hardness for the variable-rule family, not a complexity
claim for one fixed Ramsey rule. The target here is the specified cut.

## Checks and proof scope

[ProfileIncidence.agda](ProfileIncidence.agda) proves triangle exclusion for
the bipartite relation and the exact minimal-demand correspondence assuming
failure means containing an incidence edge. It does not formalize transfer,
counts, class weights or the set cover reduction.

[check_profile_incidence.py](check_profile_incidence.py) checks all 682 tables
with 1 <= p,q <= 3. It uses the grade-one transfer, enumerates minimal words,
feeds every prefix and compares the joint classifier with the input table,
including dead masses and multiplicities. It also checks the four-row triple
and an expanded example with live row weights 2,1,3 and column weights 2,1.
The latter has 14 accepted assignments. The proofs above are general; the
executable checks are finite.

**Follow-up:** [Compulsory N contacts](profile_active.md) realizes every
reduced table with the full Y neighbourhood forbidden and all cores nonempty.
It uses N order four and increases the live row weights by a common factor.
