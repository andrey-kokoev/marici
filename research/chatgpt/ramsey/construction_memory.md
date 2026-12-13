# Persistence and memory under specified additions

Fix labels and a rule. Use legal parents. A history p specifies every row,
including contacts between new sites. The decoder knows p. Only compare
parents on which p passes. The empty history is allowed.

## One history

Write L(g) for the complete plan language. Then L(g+p) is the left quotient
{q : pq in L(g)}. Write K_p(g,h) for equality of these quotients. Thus
K_empty is parent future equivalence, and K_p implies K_pq. These inclusions
compare the same parents. The legal domain can shrink with each step.

For target equality T (e.g. same old contact, or same original language),
p preserves T iff K_p implies T on its legal domain. Exact recovery of the
original language is equivalent to injectivity of the quotient map on the
parent languages that accept p. Equivalently, for each distinct pair of
such languages, their symmetric difference contains a plan starting with p.
The new answers select a subset of the old tests; they do not create a new
old distinction on the common domain. Admission of p itself is information
if it was not known beforehand.

[ConstructionMemory.agda](ConstructionMemory.agda) proves forward inclusion
(`grow`, `retain`) and the composition rule (`Target.compose`). A reversible
first step followed by a step reversible on the reached states preserves the
original distinction. Testing each addition **alone on the original states**
does not verify the second premise.

## All histories

Connect g,h by an undirected edge if some common legal p has K_p(g,h).
Call this a direct merge. For finite clique prohibitions the same graph can
be defined by shared terminal plans: from equal residual languages continue
with a common maximal suffix. Such a suffix exists by the finite Ramsey
theorem. Conversely two legal terminal results both accept only the empty
plan. A common passing plan need not be maximal for both parents.

A target survives every known history iff it is constant on each connected
component. Necessity follows along any chain of direct merges. Sufficiency
holds because each direct merge lies in one component. Thus the component
label is itself persistent and determines every persistent observation.
`Invariant.respects`, `propagate`, `recover` prove the chain criterion. The
terminal characterization is a mathematical deduction. For persistence
under one addition only, restrict the edges to histories of length one.

Memory has a different condition. Connect only direct merges that disagree
on the target. A memory label suffices iff its values differ across every
such edge. The decoder receives the history, final language and memory.
All compatible parents then have the same target value. This is a proper
coloring condition, not a requirement for distinct values across a whole
component. `Invariant.separate` and `sufficient` prove the criterion with
M denoting agreement of memory. For a fixed known history use just its edges.
If memory consists of old contact readings, it must hit each conflict pair's
contact difference set. If only old plan answers can be saved, use their
language symmetric differences instead. An empty difference means recovery
from that source is impossible. For original-language recovery one can work
on future classes instead of labeled graphs.

## Information loss can require several additions

[check_construction_memory.py](check_construction_memory.py) checks [3,4]
on four old sites. The bit encoding uses 01,02,12,03,13,23 in that order.
The script checks every legal parent. It compares rows and N-linked doubles,
which determine the complete language by the minimal rejection argument in
[signed recovery](signed_recovery.md). Either single addition (Y set {0} or
{1,2}) is injective on parent languages wherever legal. Now add both, with
mutual N. Exactly one nonsingleton group of original tables merges:

| Y edges | 01 | 02 |
| --- | --- | --- |
| 01,13,23 | Y | N |
| 02,13,23 | N | Y |
| 01,02,13,23 | Y | Y |

The three final tables accept exactly rows with Y sets {3,4}, {4,5},
{3,4,5}. No two additions pass together: each row meets site 4 in Y and
there is no passing N-linked double. The loss occurs before termination.
On the entire domain, 12,03,13,23 survive; 01 and 02 each fail. To recover
the original class from old contacts, both 01 and 02 are necessary and
together they suffice. Each has a conflict pair differing only there.

More generally fix a proposal and a pair of parents on which the full
proposal passes. On subsets of the new sites, loss of this pair's distinction
is upward closed. Reorder the new sites to put a chosen subset first, then
apply forward inclusion. Relabeling the new sites bijects the suffix tests.
Thus subsets that preserve the distinction form a simplicial complex for
initially distinct parents. Intersect these complexes for a fixed family of
parents that all accept the proposal. Do not vary the family with the subset:
a pair that has merged can disappear from the domain when an addition fails.
The example gives a minimal two-site loss even on the fixed common domain.
