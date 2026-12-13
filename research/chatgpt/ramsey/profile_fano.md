# A grade-one obstruction at N order three

**Question:** With the Y restriction active and all N cores nonempty, can an
initial grade-one cut realize every reduced live table at N order three?

**Answer:** No. The seven lines and seven points of the Fano plane give a
counterexample. The number of old sites and the Y order can vary.

## Scope and result

Use ordinary contact bounds, no reference restrictions, and the complete
initial minimal failure relation at horizon one. A cut partitions the demand
bits and core counts arbitrarily. Keep all assignments on both sides, then
drop dead classes and merge equal rows and columns. Do not fix a core first.

Suppose the live table is nonempty. Suppose every two rows have a common
column and every two columns have a common row. Then all count coordinates
are on one side. Call this the row side, transposing the table if necessary.
**At most two columns cover all rows.**
Multiplicities do not affect this
claim. In particular a witness before reduction still gives a cover after
reduction. Disjoint nonempty supports cannot merge or acquire an intersection.

## Contact facts

Let G be the triangle-free graph of N contacts. With rule [h+1,3], an active
Y restriction means that the independence number of G is h. A new site must
have an independent N neighbourhood meeting every maximum independent set:
the first condition prevents an N triangle and the second prevents a Y clique
of size h+1. These conditions suffice. The cores are the inclusion-minimal
independent sets meeting all maximum independent sets. Call a set meeting
all of them a transversal.

The ordinary transfer gives these same cores. Every old Y clique of size h
is excluded from the new Y neighbourhood by the old one-row bound, or, if it
uses the last site, by the two-row common Y bound on the other h-1 sites.
The N bound excludes old edges and edges at the last site by the triangle
test. Conversely actual extensions pass both bounds. In particular the Y
complement of each minimal independent transversal is maximal: enlarging it
would leave a proper subset of the transversal. A larger independent
transversal cannot have a maximal Y complement. This argument uses the
ordinary sound bounds with the clique restrictions, not arbitrary filters.

For a fixed core K, a demand D fails iff K union D contains an edge. Indeed,
K already meets the Y requirement. Write U(K) for the union of the open N
neighbourhoods of its sites. The minimal demands are exactly

* singleton {v} for v in U(K), and
* edge {u,v} with both endpoints outside U(K).

This follows by minimizing e minus K over all edges e. Every live word uses
exactly one count of one. Every core contributes a word if G has an edge;
without edges the live table is empty.

## Proof of the cover condition

**1. Locate the counts.** If there are counts on both sides, a prefix with
count one can accept only suffixes with total count zero. A prefix with count
zero can accept only suffixes with total count one. Both kinds occur because
every core contributes. This contradicts row intersection. Thus after a
possible exchange of sides all counts are on the row side. Write X for the
row-side demand sites and Z for the column-side demand sites.

Assume that no column alone covers all rows. In particular the table is not
a single cell. The following arguments use actual suffixes before reduction.

**2. No live empty suffix.** A prefix accepting the empty suffix has a minimal
demand already. It accepts nothing else. Row intersection would then make
the empty suffix universal. Thus no minimal demand lies entirely in X. In
particular U(K) lies in Z for every K.

**3. No live two-site suffix.** If an edge uv within Z is a live suffix, it
cannot share a prefix with singleton u or singleton v, by minimality. Column
intersection thus excludes both singletons. Neither endpoint is in U(K) for
any core. The edge is then minimal for every core. Its column contains every
prefix with no X demand. We show that these are the only live prefixes.

For any K with U(K) nonempty, a prefix with X demand {x} accepts only
singletons outside U(K). Its row is disjoint from the row for K with no X
demand: the latter accepts only singletons in U(K) and possibly edge suffixes.
Thus there is no such live prefix for K. If U(K) is empty, K consists of
isolated sites. In this case the row for K with no X demand accepts the edge
uv and only edge suffixes. A live prefix for K with a nonempty X demand would
accept only singletons, again a contradiction. Hence the edge column would
be universal. This excludes all two-site suffixes.

**4. First suppose every U(K) is nonempty.** As in step 3, for each K the
row with no X demand excludes a live prefix with a nonempty X demand by row
intersection. The only rows are therefore U(K), expressed as singleton
suffixes. Fix any edge uv of G. At least one endpoint belongs to U(K) for
every K. Otherwise uv would be a minimal demand, but we have excluded every
live demand except a singleton in Z. The live singleton columns among u and
v cover all rows. This proves the claim in this case.

**5. Now suppose some U(K) is empty.** For this core every edge is minimal.
Steps 2 and 3 force every edge to cross from X to Z. The live columns are
exactly the nonisolated sites of Z. Suppose another core J has U(J)
nonempty. It contains no isolated site, since each isolated singleton is
already a core. Also J lies in X, since U(J) lies in Z.

There is a maximum independent set with smallest X part under inclusion
that is contained on the X side in every maximum independent set. Indeed,
for two maximum sets intersect their X parts and unite their Z parts. This
gives an independent set. The opposite operations also give an independent
set. Their sizes add to twice the maximum, so both are maximum. Iterate the
first operation over all maximum sets. The resulting X part must meet J.
Choose x in this intersection. Then {x} is a core, since x belongs to every
maximum set. Its neighbourhood must meet every edge by the row intersection
argument of step 4. Thus x is adjacent to every nonisolated site of Z.

No nonisolated site of Z can now belong to any maximum independent set.
Consequently every site of X belongs to every maximum set. Each nonisolated
site of X is itself a singleton core and the same argument makes it adjacent
to every nonisolated site of Z. All edges form one complete bipartite graph
apart from isolated sites. Every live row accepts every live column, contrary
to the assumption that no column is universal.

**6. Finally suppose all cores consist of isolated sites.** Remove the
isolated sites and call the remaining bipartite graph B. It has no independent
transversal of its maximum independent sets. Otherwise that transversal would
also hit every maximum independent set of G, and minimizing it would give a
core without isolated sites. Here we use the complete core family.

In B every independent set thus has a disjoint maximum independent set.
Apply this to a maximum independent set. Its size is at most half the number
of sites, and at least half since B is bipartite. Hence every maximum set has
an independent complement. On each connected component the two sets must be
the two sides of its bipartition. If opposite sites in one component were
nonadjacent, they would form an independent pair meeting every maximum set.
This is impossible. Thus every component is complete bipartite. Rows from
different components would be disjoint, so there is only one component. Its
reduced table is a single cell. This finishes the proof.

## Counterexample and checks

Use points 0 through 6. Row i contains i, i+1 and i+3 modulo 7. The seven
rows are the lines of the Fano plane. Every two rows intersect in one column
and every two columns intersect in one row. No row or column is universal.
Two columns cover only 3+3-1=5 rows. The same calculation holds after
transposition. Thus no placement of the counts or demands works. In contrast,
[the N order four construction](profile_active.md) realizes this table under
[16,4] with 29 sites. This separates the two N orders for the stated problem.

[check_profile_fano.py](check_profile_fano.py) checks the seven signatures
and the cover condition on small graphs. It enumerates labelled triangle-free
graphs through six sites, computes legal extensions from maximum independent
sets and tests minimal failures directly. It checks every coordinate split
through five sites and every demand split with all counts on the row side at
six sites. These are finite graph checks, not transfer tests or an Agda proof.

**Follow-up:** [Reconstruction from permitted pairs](profile_reconstruction.md)
shows the cover condition is not sufficient. It gives an exact graph test
with copies for intersecting tables without universal rows or columns. The
proof does not cover a residual relation obtained by fixing one chosen core
before the cut.
