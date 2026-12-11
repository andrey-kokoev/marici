# Old key colors can reject a proposed Ramsey header

**Question:** Can the old matrix reject a new header before assigning its new keys?

**Answer:** Yes. In a named directed table let `k(x,y) = sort(T(x,y), T(y,x))`. Give each key one edge color. An extension must retain the colors of old keys. The following lemma needs only this persistence, not the formula for `T` or a particular header order.

**Lemma (inherited red-triangle obstruction).** Suppose the old obligations have at least one legal coloring. Let `u,v` be distinct old headers and `z` a proposed new header. If `k(u,v)`, `k(u,z)`, and `k(v,z)` are old keys forced red in every legal old coloring, no such coloring extends to `z` without a red triangle.

**Proof.** Extension preserves each of the three colors. The three named edges therefore make `u,v,z` red. No choice of new key colors can alter any of them. The keys need not be distinct. This is a sufficient rejection test, not a necessary one.

**Finite proposition (selection at eight, obstruction at nine).** Use the [directed rule and queue order](checkers/ramsey34_directed_readout_growth.py) from the `+1,-1` start. Forbid red triangles and blue fours. On the prefix `+1,-1,-2,+2,+3,-3,-4`, 16 assignments of colors to the 11 named keys are legal. The proposed eighth header `+4` introduces one key. Of the 32 trials extending the 16 old assignments, 12 pass the new red-triangle tests, 10 pass the new blue-four tests, and exactly one passes both. Thus exactly one old assignment extends and its extension is unique. These are counts on named keys, not graph isomorphism classes.

The proposed ninth header is `+5`. With `u=-3` and `v=-4`, the inherited keys are:

| Edge | Key | Forced color at eight |
|---|---|---|
| `(-3,-4)` | `(-3,+3)` | red |
| `(-3,+5)` | `(-2,-2)` | red |
| `(-4,+5)` | `(-1,-1)` | red |

The lemma rejects `+5` before the new key `(-5,-5)` is assigned. This rejects the specified update, not every nine-vertex Ramsey graph. The unrestricted parity argument is separate.

**Verification.** The [incremental checker](checkers/ramsey34_key_extension_precondition.py) retains every legal old assignment, tries only colors of new keys, and checks only vertex sets containing the new header. This counts all extensions because all old obligations remain satisfied. The [deduction checker](checkers/ramsey34_readout_source_propagation.py) independently derives the forced colors from the directed model without reading the witness.

## One-key extension lemma

**Lemma.** Fix a legal parent assignment and a proposed header. Suppose inherited keys keep their values and every undetermined pair has the same new binary key $x$. Consider each forbidden all-$b$ set containing the new header. If any such set already has every pair fixed to $b$, no extension exists. Otherwise, exclude $x=b$ exactly when at least one such set contains $x$ and all its fixed pairs have value $b$. The values left are exactly the legal extensions.

**Proof.** Sets not containing the new header are unchanged. In a set containing it, one fixed pair different from $b$ suffices to satisfy that obligation. Without such a pair, the set either already violates the obligation or violates it precisely when $x=b$, regardless of how many times $x$ occurs. Taking all obligations gives both directions.

**Finite proposition (`+4`, two seed conventions).** On the seven-header prefix above, the original rule admits 16 named parent assignments and the revised four-corner seed admits 8. Under each convention exactly one parent has nine old pairs valued `1` (pairs, not distinct keys), and it is the only parent that admits `+4`. The [partial-matrix checker](checkers/ramsey34_partial_pair_refinement.py) counts the old assignments and independently checks both new-key values against all obligations.

For that parent, in prefix order the new row is `x,0,1,x,x,1,0`, where `x` is the value of key `(-4,-4)`. The old pair `(+1,+2)` has value `1`, so `(+1,+2,+4)` reads `1,x,x`. This excludes `1`; no triangle or four-set excludes `0`. The row is therefore forced. The count identifies the parent on these two finite tests; it is not a general maximization rule.

**Old-key projection.** Let P be old legality and N(x) the conjunction of obligations introduced by `+4`. Substitution eliminates the shared key: F = N(0) or N(1). The [symbolic checker](checkers/ramsey34_project_eighth_row.py) tests both implications under P and verifies that F is equivalent to exactly nine old 1-pairs, without listing parents. It also gives a smaller address test. Under the original rule, F is equivalent to all three pairs from `+1` to `−4,−2,+2` having value 1. Under the revised four-corner seed, the pairs to `−4,−2` suffice. These are shortest conjunctions of individual old-key literals in the respective models, not minimum-size arbitrary formulas. The five forced 1-keys have multiplicities 1,2,2,3,1 in the old matrix. This is a prefix-specific equivalence, not a general maximization law.

**One insertion earlier (revised seed).** On the legal six-header prefix `+1,−1,−2,+2,+3,−3`, continuation through `−4,+4` is equivalent to four old pair values: `(+1,+2)=1`, `(−2,−3)=0`, `(−1,+2)=1`, `(+1,−2)=1`. Four old triangles then force the other four old keys. For the `−4` row, the downstream requirement fixes `(+1,−4)=1`; in the four-set `(−1,−2,−3,−4)` all pairs except `(−3,−4)` are zero, forcing that last pair to 1. The resulting row in prefix order is `1,0,0,0,1,1`. The [backward projection checker](checkers/ramsey34_project_seventh_row.py) eliminates the two fresh keys and verifies necessity, sufficiency, and minimum conjunction size four over individual old keys. This is a precondition for reaching eight, not for adding `−4` alone.
