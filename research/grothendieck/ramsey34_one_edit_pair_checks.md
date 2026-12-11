# One edited pair in (3,4): binary tests for a newly legal row

**Question:** When one blue pair becomes red, can we decide whether the edit admits a previously illegal next row?

**Answer:** Yes. Use one 2-CNF instance per destroyed blue triple. A 2-CNF instance is a conjunction of clauses with at most two literals each. This is a proved companion to THR-23, not an application of its matched-base assumptions.

Start with a legal (3,4) parent: it has no red triangle and no blue four. Change the blue pair `uv` to red. Require that `u` and `v` have no common red neighbor, so the edited parent is still legal. A variable `x_i` means that the new row selects old member `i` as a red contact. A legal row selects no red pair and hits every old blue triple in the edited parent.

A row that becomes legal must miss a blue triple destroyed by the edit: the new red pair can only add a restriction on red contacts. Each destroyed triple contains `u` and `v`. For one such triple `D`, fix all its variables to false. This ensures that any successful row on this branch was illegal before the edit.

- For each edited-parent red pair `ij`, add `not x_i or not x_j`.
- For each surviving blue triple containing `u` or `v`, require at least one of its other two members. Apply the fixed false values from `D`.
- These clauses suffice even for a surviving blue triple `abc` disjoint from `u,v`. The red neighborhoods of `u` and `v` are disjoint. Thus one endpoint, say `u`, has at most one red contact in `abc`. Say `a,b` are blue to `u`. Then `uab` is a surviving blue triple. Its clause requires `x_a or x_b`, which already hits `abc`.

All retained clauses are necessary. The last step proves they are sufficient. There are at most two branches: distinct third members of destroyed triples must be pairwise red (otherwise there was a blue four with `uv`), and three pairwise red members would form a red triangle. If there is no destroyed triple, there is no gain. If there are two, their solution sets can overlap; do not add their counts without subtracting that overlap.

**Exact count:** Fix a missed destroyed triple `uvx`. In the edited parent, among skipped blue neighbors of `u`, each pair must be red: a blue pair would give a missed surviving triple with `u`. There are at most two such neighbors because red triangles are forbidden. One is already `x`. The same argument applies at `v`. Every member outside `uvx` is blue to at least one endpoint, by triangle safety. Therefore at most two further members can be skipped. Enumerate zero, one, or two extra skips, take all remaining members as red contacts, and test the row. Order the destroyed triples and count the row only for the first one it misses. This counts each new row once, with at most `2 * (1 + (n-3) + binom(n-3,2))` candidate trials per edit when a destroyed triple exists. This bounds candidate trials, not total execution time.

[Checker](checkers/ramsey34_one_edit_count.py): exact agreement with direct enumeration for all 149 triangle-safe edits of the 45 catalogue parents of orders 3 through 8, including edits with no surviving blue triple.

**Direct incidence count:** In each branch, add earlier destroyed triples to the obligations that must be hit. Remove the fixed skipped triple from each obligation. An empty remainder makes this branch impossible; a singleton forbids skipping that member; a two-member remainder forbids skipping that pair. Larger remainders cannot be fully skipped. Let `m` be the number of red edges outside the fixed triple, and `d(v)` the degree there (including edges to vertices forbidden to skip). The extra skips must cover all `m` edges. Zero skips work iff `m=0`. One eligible skip `v` works iff `d(v)=m`. Two eligible skips `v,w` work iff the pair is not forbidden and `d(v)+d(w)-[vw red]=m`. Count degree sums from a histogram of eligible vertices, then correct just the red or forbidden pairs, once per distinct pair. This computes the branch count without testing completed rows. The checker compares all three methods on the same 149 edits.

**Unanswered:** No runtime advantage over direct enumeration on these small parents has been established.
