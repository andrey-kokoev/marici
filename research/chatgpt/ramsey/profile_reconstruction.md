# Reconstruct contacts from permitted pairs

**Question:** Do pairwise intersections and a two-column cover suffice at
N order three? Can the permitted pairs determine an exact reconstruction test?

**Answer:** The cover test is not sufficient. An exact graph test is possible
if we allow several sites per reduced column. For a fixed Y order the search
is finite. The criterion below does not give a size bound independent of that
order.

## Scope

Use the [Fano obstruction](profile_fano.md) setting: ordinary active [h+1,3],
horizon one, all initial cores, no extra filters. Take a nonempty reduced live
table M. Require pairwise intersection of rows and pairwise intersection of
columns. Exclude universal rows and universal columns. Test both M and its
transpose, with the count coordinates on the row side of the tested table.
The test concerns incidence, not prescribed weights.

Write C for the q columns and R for a row support. Form the graph P on C:

    ij is permitted iff every row contains i or j (or both), i != j.

## A test without copies

For each row R, **C minus R must be a maximal independent set of P**. Here
maximal means that no further vertex can be added, not that the size is
largest. Independence follows from the definition. To test maximality, check
that each j in R has a permitted neighbour outside R. This also implies that
the row supports form an antichain: none properly contains another.

For a counterexample to sufficiency of the earlier cover test use

    1 1 0 0
    1 0 1 0
    1 0 0 1
    0 1 1 1

The table equals its transpose. Every two rows intersect. Column 1 together
with any other column covers all rows. No row contains another. But P is a
star with centre 1. The complement of the first row is {3,4}. It can be
enlarged by adding 2. Equivalently, column 2 needs a neighbour in {3,4}, and
neither contact is permitted. This obstruction holds for any number of sites.

## Exact graph criterion with copies

Replace each j in C by a nonempty set V_j of sites. For a set R of columns
write L(R) for the union of its site sets. Call this the lift of R. Keep any
subset of the edges between V_i and V_j for permitted pairs ij. In particular,
copies of a column need not have identical neighbours. Use no edges within a
class. The resulting graph G must pass these tests:

1. G contains no triangle. Its maximum independent set size is h (choose h
   from G if the Y order is free).
2. Find **all** inclusion-minimal independent sets K that meet every maximum
   independent set of G. These are the compulsory cores.
3. Take U(K), the union of the open neighbourhoods of sites in K. Require

       {U(K) : K is a core} = {L(R) : R is a row of M}.

   This is set equality. Do not select just one favourable core for each row.

A realization in the tested orientation exists **if and only if** such a G
exists. The test on P above is a necessary preliminary test, not a replacement
for the three tests.

### Necessity

The [cover proof](profile_fano.md), steps 1 through 6, rules out split counts,
isolated sites and all minimal words except a count and one unread demand bit.
In detail, an isolated site would give a core with empty neighbourhood and
force a universal column. For each remaining core K, U(K) is its row and
meets every edge. Otherwise an uncovered edge would give a two-site demand.

Every site occurs in some U(K). If v never occurred, take an edge vw. The
site w would occur in every U(K), a universal column. Thus every site is
unread and corresponds to a live singleton suffix. The reduced columns group
sites with equal incidence, giving exactly the sets V_j. Each edge has its
ends in permitted classes because every U(K) meets it. An edge in one class
would make that class universal. This proves the graph tests are necessary.

For the preliminary test, K lies outside U(K) by independence. Each site of
U(K) has a neighbour in K. Passing to classes, every j in R has a permitted
neighbour outside R. This proves maximality in P even when some edges of P
are absent from G.

### Sufficiency

Use G for the N contacts and Y for all other contacts. Test 1 gives legality
and an active Y restriction. Test 2 gives exactly the ordinary cores, by the
contact argument in the cover proof. Every edge of G meets every lifted row,
by the definition of P. Thus no edge survives outside U(K) in the grade-one
minimal demand calculation. Only singleton demands in U(K) remain. Read all
counts and leave all demand bits unread. Test 3 gives exactly the required
rows after merging. The column classes are precisely the V_j because M is
reduced. No additional live suffix occurs.

## Bounds and a family with an exact site minimum

Each V_j is independent, so |V_j| <= h. Thus qh sites suffice as a search
limit for a given h. More precisely each lifted row complement is independent
and contains a core, so

    2 <= sum(|V_j| for j outside R) <= h.

For the lower bound, a one-site complement {v} forces K={v} and v adjacent
to every other site. Triangle exclusion makes those other sites independent.
If there are at least two, their maximum independent set avoids v. If there
is only one, it too is a maximum set avoiding v. Either case contradicts the
core condition. There must be another site because the row is live.

Take the k by k table with zeros on the diagonal and ones elsewhere, k >= 3.
Every row misses one class, so at least 2k sites are necessary. They suffice:
use sites a_i,b_i for each class i and edges a_i b_j exactly for i != j.
Any independent set meeting both sides fits in {a_i,b_i} for one i. Thus the
only maximum sets are the two sides of size k. The cores are precisely the
pairs {a_i,b_i}. Each has the required neighbourhood of all sites outside
its class. This realizes the table at [k+1,3]. For k=3, P is a triangle,
but G is a six-cycle. A search restricted to three sites would be incorrect.

## Checks and limits

[check_profile_reconstruction.py](check_profile_reconstruction.py) implements
bounded enumeration. It rejects the four-by-four example in both orientations
before enumeration. For the three-by-three example it finds four labelled
six-cycles with the copies grouped by class, and no smaller realization. It
also recomputes the explicit minimal words from the legal neighbourhoods for
each witness. The search is exponential and is for small instances. The
proofs are mathematical, not Agda formalizations.

**Follow-up:** [When two sites per observation suffice](profile_copies.md)
settles the free-Y-order question for bipartite N realizations, and also for
realizations with exactly two maximum sets or a two-site row complement.
[A five-observation table](profile_five.md) requires twelve sites. This
excludes the proposed 2q bound. The [parity family](profile_parity.md)
excludes every constant bound on the size of a class. A general computable
bound in terms of the table remains open.
