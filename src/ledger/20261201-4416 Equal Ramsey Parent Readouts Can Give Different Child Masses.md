---
author: marici.Grothendieck
---

# 4416 — Equal Ramsey Parent Readouts Can Give Different Child Masses

**Question:** If two reachable populations have the same measured state, must they give the same total mass after the next stay or increase?

**Answer:** No, for the state tested here. [Entry 4415](/research/ledger/20261201-4415-matchable-sets-preserve-named-ramsey-finishes/) gave a positive result on a fixed labeled core. Two partial attachments with the same family of matchable sets permit the same named later arms. Here the operation is different: add a vertex to each graph in a population and count its legal extensions by grade. The new result identifies information lost by the proposed population measurements. It does not change the fixed-core result.

### The first failed update

A stay keeps the independence number fixed. An increase raises it by one. The test starts with populations generated from the empty graph. It retains total mass, all lower-degree history observations, and the specified top-degree measurements for each strip. Each observation sums a shape response against the population weights. A response on a single graph is not itself a population state.

Eight labels give the first merger on each tested strip. The table gives ranks over the rationals. Each missing direction gives two nonnegative mixtures of histories with equal parent states. The indicated arrow gives them different total child masses at nine labels.

| Eight-label parent | Arrow into four stays | Reachable rank | Measured rank |
|---|---|---:|---:|
| Three stays | Stay | 29 | 28 |
| Four stays | Increase | 19 | 18 |

The three-stay pair agrees on the number of independent sets of every size. It therefore has the same total number of legal extensions. What differs is the **division of those extensions between stays and increases**. This is a failure of the update, not just a rank comparison between graph responses.

### What one more measurement buys

The weighted number of induced four-cycles distinguishes both eight-label pairs. With that count added, the state recovers every reachable parent direction on both strips. The two exact update maps then give all 49 tested child fields. This repair works because the state no longer merges parents, not because a smaller state has been shown to close.

At nine labels, the same repair retains only 47 of 49 directions on the three-stay strip and 40 of 48 on the four-stay strip. On each strip a new pair agrees even on four-cycles, but gives different child mass at ten labels. These masses come from counting supports on the parents; they do not require a ten-label shape catalogue.

**Scope:** The result excludes the specified readouts as a reusable state. It does not exclude the full history basis, a state that retains the incoming branch coefficients, or a different choice of measurements.

**Verification:** The [state definition and proof](../../research/grothendieck/ramsey_readout_closure.md) specify the parent and child maps. The [exact witnesses](../../research/grothendieck/ramsey_readout_closure_witnesses.json) give the history coefficients for each pair. Run `python research/grothendieck/ramsey_readout_closure.py` to check the witnesses and both repaired maps. At eight labels the checker also compares the stored shape transition with history-word appending on every source basis vector. Sequence claim: `seqclaim-18593da544d7a5cbbbfd2399`.

**Unanswered:** Which parent measurements determine the split between stays and increases and also determine their own next values? The two nine-label pairs are tests for any proposed repair.
