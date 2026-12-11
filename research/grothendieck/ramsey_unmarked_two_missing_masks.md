# Full separation on the two-missing-mask family

**Lemma.** In the six-hub parent family below, the unfiltered unmarked pair support U(P) determines the marked parent up to transport of the hub and outside labels. This is a family result, not a general inverse for order 19.

Use the template of [the equal-diagonal example](ramsey_unmarked_equal_diagonal_pair_separation.md). The six hubs are independent. Each outside label misses exactly two hubs. Use two copies each of 01 and 02 and eight distinct pairs on 1,…,5. Thus exactly two edges of the indexing K5 are omitted. Every choice is live. There must be one contact to each doubled type, and the sole possible and necessary hub contact is 0. Old hubs have distinct incidences: the multiset of available masking pairs gives each hub at least two distinct incident pairs (only two K5 edges are missing), and two different hubs can share at most one distinct incident pair. The child has distinct neighborhoods, minimum degree three and is connected. Each old hub contacts at least six outside labels; after reserving one selected copy for c, Hall's condition for the six old hubs holds: sets of at most five hubs have at least five choices, and the union for all six is all eleven remaining outside labels. This gives a seven-edge matching. Together with the independent twelve-side it proves allowance twelve. Thus each parent's diagonal consists of one total a, despite permutations within a doubled type.

**Blade computation.** For an exact old-hub sector T, the trace is W(T)=2^z(T)+[0 not in T]2^(z(T)−j(T)), with z and j the counts of all masks and selected masks containing T. The empty sector, singleton 0, all pairs, and all grades above two contribute 5120+16+47+58=5241 regardless of which two edges are missing. Let r_i be the number of missing edges incident to i. The five remaining singleton weights are 96/2^{r_i} at i=1,2 (special hubs) and 32/2^{r_i} at i=3,4,5 (ordinary hubs).

Two missing edges either meet or form a matching. For meeting edges the center class and number of special leaves determine the orbit. For a matching using one special endpoint there is one orbit; using two, there are two possible pairings. Permutations within the two hub classes preserve all marks up to transport. Conversely the doubled masks distinguish 0 and the special pair intrinsically.

| Missing-edge pattern | a | Labeled choices |
|---|---:|---:|
| Meeting, ordinary center, no special leaf | 5473 | 3 |
| Meeting, ordinary center, one special leaf | 5441 | 12 |
| Meeting, ordinary center, two special leaves | 5409 | 3 |
| Meeting, special center, no special leaf | 5425 | 6 |
| Meeting, special center, one special leaf | 5393 | 6 |
| Matching, one special endpoint | 5433 | 6 |
| Matching, special–special plus ordinary–ordinary | 5401 | 3 |
| Matching, two special–ordinary pairs | 5401 | 6 |

These counts sum to 45 = binom(10,2). Only the last two orbits share a diagonal. As proved in the linked note, the slot (5401,5291) is absent for special–special plus ordinary–ordinary and present for two special–ordinary pairs. Thus the diagonal plus that one slot separates all eight orbits. This is an exact symbolic classification in the stated family; no branch over legal deletions or parents was run.
