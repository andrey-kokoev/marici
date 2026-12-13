# Shared switches and one incoming row

**Question.** Can switches share sites and still select any relation on the
free contacts of one row? **Answer.** Yes, under [3,k+4] for k positive.
The rule varies with k. This is a construction theorem, not a claim about
all hosts under a fixed rule.

## Row algebra for a matched host

Fix m >= 2 ordered pairs L_i,R_i. All Y edges go between the two sides;
write E(i,j) for Y on L_i R_j. Require E(i,i). Use [3,m+1]. The parent
is legal: it is bipartite in Y, and an N-clique contains at most one site
per pair. Each side attains m. All maximum N-cliques select one site per
pair. Selecting L_i forces L_j along every arc i -> j of E, since R_j
is then unavailable. Conversely, any forward-closed index set U gives a
maximum N-clique: take left on U and right elsewhere.

Let a test site join the left indices A and right indices B in Y. It passes iff

1. E has no arc from A to B (no Y triangle), and
2. there is an E-path from B to A (no avoiding N-clique of order m).

For (2), a maximum N-clique avoiding the row must choose left at B and
right at A. Forward closure forces left throughout Reach(B). If Reach(B)
misses A, choose U = Reach(B) to obtain an avoiding clique. Thus a passing
row always has a passing two-contact subrow, retaining just the path ends.
A superset still requires the separate triangle test.

In Boolean matrix notation, the passing pairs (left i, right j) are

    W = complement(E) AND transpose(E*)

where E* is reflexive transitive closure. Closing a host to further rows
means W is empty, or transpose(E*) is contained in E. Since E is reflexive,
this is equivalent to E being an equivalence relation. The Y graph is then
a disjoint union of complete balanced bipartite graphs, one per class.

### Composition on a shared interface

Keep matched indices and their orientations fixed. For pieces with compatible
specified arcs (unlisted cross arcs absent), compose by union on the common
index set. Then (E1 union E2)* = (E1* union E2*)*: split paths into runs in
each piece, or expand the runs. For probes restricted to interface indices,
retain direct arcs and reachability separately on that interface. Paths may
pass through interior indices. When pieces intersect only on the interface,
compose the restricted reachability tables by the same closure formula. This
describes **one-row** tests, not automatically complete language equivalence.

For two individually closed pieces the union is symmetric. It stays closed
iff all connected classes are complete. A missing cross arc between two
indices linked through the interface supplies a passing probe. Adding all
missing arcs inside connected classes is the unique least closed enlargement
if only adding Y arcs is allowed: every equivalence containing the union
contains its transitive closure. For example classes {0,1} and {0,2} give
path 2 -> 0 -> 1 but no 1 -> 2. The test L_1,R_2 passes. Adding 1 -> 2 and
2 -> 1 closes the host. This is why identifying switch sites alone fails.

### Scope beyond one row

For a specified suffix, check that its own Y graph has no triangle, that
each new Y-neighborhood is independent on the parent, and that Y-linked
new sites have disjoint old Y-neighborhoods. These are all Y cases. For
each N-clique T of new sites, delete the union of their old Y-neighborhoods
from the old Y graph, leaving H_T. Require

    |T| + alpha(H_T) <= m.

Indeed, any N-clique with exactly T as its new part extends T by an independent
set of H_T, and conversely. Since the remainder is bipartite, alpha(H_T)
equals its order minus its maximum matching size by König's theorem. For
one new site only the existence of an avoiding maximum set matters; for
several sites smaller sets can matter. The private-loss proof below needs
only terminality or one passing row on exactly one side.

## One row for every Boolean relation

Fix k >= 1. Take k+1 matched pairs indexed by 0,...,k and a separate marker
on four sites p,q,r,s. Put the marker first, then L_0 through L_k, then
R_1 through R_k. The only new site is R_0. All contacts between marker and
switches are N. Marker Y edges are pq,rs on the first parent and pr,qs on
the second. Each marker adds two disjoint matched pairs (orient locally;
no labels move). Thus m=k+3. The rule is [3,k+4].

For reference word a, use the following old Y edges on the switches:

* L_i R_i for i positive;
* L_0 R_j for each positive j with a_j=Y;
* L_i R_j for all positive i,j with a_i=a_j=Y.

All other old contacts are N. In the new row use Y to L_0, x_i to L_i for
positive i, N everywhere else. The instructions depend on x, never on a or
the marker. Every endpoint is a matched host, so every choice is legal.
Parents are legal by restriction. All other marks stay fixed.

If x=a the switch relation has class {0} union {i:a_i=Y} and singleton
classes elsewhere. Both markers are closed. Thus both complete languages
consist of the empty plan. The third old-edge clause is precisely the
completion needed to remove interference through index 0.

If a_i=Y and x_i=N, the test L_i,R_0 passes on the switch by arc 0 -> i
and absence of i -> 0. If a_i=N and x_i=Y, use L_0,R_i instead. Add p,r
to the test's Y-neighborhood, with all remaining contacts N. On the first
parent this keeps Y safety and cannot undo the path. On the second it makes
a Y triangle with pr. No relabeling of the test is allowed or needed.

The distinction d_a therefore merges exactly at x=a. Each original pair is
distinguishable: choose a mismatching row and append its test. For a desired
relation C require d_a for each a outside C. The accepted choices are exactly
C by [private losses](reverse_construction.md). The same old family and the
same free contacts work for all C. The empty relation is inconsistent.

## Verification and limits

[MatchedObservation.agda](MatchedObservation.agda) proves the abstract
path/avoidance implications and equivalence-relation criterion for matched
selections, with explicit decision hypotheses. The translation from cliques
and the one-row construction above are mathematical proofs, not Agda proofs.
[check_matched_observation.py](check_matched_observation.py) compares the
path criterion against direct clique tests on representative interfaces and
checks construction certificates for k=1,2,3. No marked move is proposed:
neither marked-state round trip is claimed or verified. The result does not
assume that any observation suffices to recover the full marked graph.
