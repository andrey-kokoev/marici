# Count eligible core occurrences instead of listing multisets

**Question:** Can we initialize the [joint obstruction basis](profile_future.md)
without listing every multiset? **Answer:** Yes, as a symbolic representation.
An explicit list can require one entry for every multiset of the last grade.

## One rule per forbidden set

Keep the same finite labels, core types, bounds and grade limit T. A test
(D,m) specifies a demand D and a multiset m of at most T core occurrences.
For each minimal forbidden set F of grade j, use the rule

    sum of m(K) over core types K with F minus K contained in D >= j.

Read this as a lower bound on the sum. The test fails if any rule holds.
Indeed a group of j positions violates the bound through F exactly when
F lies in D union the intersection of its cores. This requires every chosen
core to contain F minus D. There must be at least j such occurrences, and
any j suffice. Thus initialization reads just the forbidden sets and grades.
No multiset choices are necessary. This does not remove the cost of finding
the forbidden sets from the upper bounds.

## Update a rule

Use triples (A,F,j). A rule requires A contained in D and at least j cores
that contain F minus D. Initially A is empty. At j=0 only A matters.
After one core K, keep the old rule (ignore K). For positive j also insert

    (A union (F minus K), F intersect K, j-1).             (use K)

The labels missing from K must now belong to D. They cannot simply be
discarded. Once this condition holds, later occurrences need to supply only
the labels in F intersect K that D does not supply. These two cases prove
the update. Remove rules whose count exceeds the remaining length. Remove
mandatory labels from F. A rule (E,G,i) makes (A,F,j) redundant if E is
contained in A, G is contained in A union F and i <= j. These reductions
preserve failure, but do not make rule lists canonical.

## Represent exactly the minimal pairs

Use a fixed order of demand bits followed by the core multiplicities. A path
in a decision diagram specifies one test. Keep two sets of residual rules:

* B tests failure of the chosen prefix with the remaining suffix.
* S tests failure after one deletion from the chosen prefix with that suffix.

Start with the initial rules in B and no rules in S. For each next coordinate
value v, restrict both families to v. If v is positive, also add to S the
restriction of the **old B** to v-1. The suffix budget always uses the actual
value v, not the smaller value. A selected demand bit removes its label from
A and F. A core count uses the core update repeatedly. At the end accept
exactly when B holds and S does not. A smaller failed test exists iff a
single deletion fails, by upward closure. The diagram therefore represents
all and only the minimal pairs. Equal residual subproblems share one
calculation. Equal lists of labeled outgoing arcs at the same level share
one node. Count paths by summing child counts, once per arc.

For a fixed coordinate order and domain, the resulting diagrams are canonical
up to node names: every outgoing value specifies the corresponding suffix
language, and empty branches are omitted. Compare structures, not numeric
node IDs allocated by separate runs. Neither the number of residual problems
nor the diagram size has a general polynomial bound from this argument.

## Why an explicit list can be too large

Use [n,n] for n >= 4. Take n-1 old sites with all contacts Y, including b.
Add a with ab=N and all other contacts Y. Both graphs are legal. Take N as
the target color and T=n-2. On the old sites a block of up to T N-linked
sites with all cross contacts N passes: an N clique uses at most one old
site. The transfer formula thus gives the full set below T. At T the only
forbidden set is {a,b}. The only N edge is ab.

A Y neighborhood must omit at least one site from each of the two Y cliques
of order n-1 (omit a or omit b to obtain these cliques). No N restriction
applies to one row. Thus the cores are {a,b} and one singleton for each of
the other n-2 labels. There are n-1 core types. There is only one count rule.

For each multiset of size T the smallest failed demand is empty if every
occurrence is {a,b}, and {a,b} otherwise. No shorter multiset can fail.
Every one of these pairs is minimal, and there are exactly

    binomial(2n-4, n-2)

of them. This is exponential in n. It is an output-size obstruction to an
explicit list, not a lower bound on a symbolic algorithm.

## Verification

[ProfileCounts.agda](ProfileCounts.agda) proves the ignore/use update in
both directions for a positive threshold. The reverse proof uses decidable
core membership. The zero case is independent of the history. The graph
family and diagram proof above are mathematical deductions.
[check_profile_counts.py](check_profile_counts.py) compares the expanded
diagram with the explicit basis at all 381 small histories of the earlier
check. For the size family it starts with the derived single rule and counts
paths without expansion. Nonterminal node counts are not runtime or memory
measurements.

**Follow-up:** [Coordinate order and width](profile_width.md) gives an exact
small-instance order test, an incidence bound and a legal family with an
exponential difference between orders.
