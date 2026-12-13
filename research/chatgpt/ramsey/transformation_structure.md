# What changes when we add a site?

Use the [research objective](objective.md) and [contact definitions](contact_language.md).
Fix a rule, a legal ordered graph g and unchanged marks. Distinguish a
change of a proposed row from an edit to an existing edge. The results
below do not authorize an edit to the graph.

## Objects and maps

| Input | Operation and output | Information and inverse status |
|---|---|---|
| Ordered parent, chosen passing row x, marks | [Add](Contact.agda) the last site p | Removal recovers the source. Addition after removal recovers the target. Neither law selects x. |
| Realizable pair table, chosen row, marks | [Update](PairRoundTrip.agda) the pair table | Restriction and reading pairs with p recover the source. Rebuilding recovers all target entries and marks. |
| Old clique family and link to p | [Grow](FamilyGrowth.agda) a clique layer | The slice without p recovers the old layer. Where that layer already holds, the union need not reveal the link. |
| Decidable upward family | [Dualize](ContactDuality.agda) by complement and negation | Double application recovers membership in both directions, not a generator list or marked state. |
| Parent and proposed row | [Test](Extension.agda) the boundary cliques | The answer determines legality, not the row. [Dependence](ContactDependence.agda) detects redundant tests. [Saturation](Saturation.agda) detects absence of a passing row. [TransversalStep](TransversalStep.agda) updates minimal hitting sets. |
| Parent and chosen row | [Read](Delta.agda) labeled triangle changes | These determine all higher clique changes. Do not assume they determine the row. |
| Parent and plan | [Predict](Forecast.agda) acceptance | Equal futures need not imply equal contacts. [Removal](Visibility.agda) can expose differences. [Pair tests](PairObservation.agda) recover contacts, not marks. |
| Full second row | [Split](Continuation.agda) into old row y and mutual color c | Packing after splitting recovers all entries. Splitting after packing recovers both parts. Projection to y alone loses c. |
| Candidate rows after addition | [Update](PartnerGrowth.agda) their mutual compatibility | Old compatibility is necessary. A new common-clique test can exclude a color. This test does not reconstruct the source. |
| Background z and free directions I | [Test](FaceGrowth.agda) all settings of one candidate | Subsets of a passing mask pass. The family of answers need not recover the contacts needed for the next update. |

## Dependency of the update

```text
old boundary cliques ──> passing rows ──> old faces at z ──────┐
                                                              ├─> child faces
old cliques one order smaller + x ──> shared-clique tests ────┘
                                      at the allowed corners
```

The first branch describes one addition. The second branch supplies the
information for a second addition. The [face update and counterexample](contact_language.md#how-an-addition-changes-independent-directions)
show why the first branch alone cannot replace the second. For a fixed
parent the tests compose by updating the graph before the next step.
Nothing here proves that changing the order of additions preserves marks.

## Open question

For fixed x and z, only missing sets that fit inside old faces can change
an answer. Different shared cliques can therefore have the same observable
effect. Which distinctions between them become visible after another
addition? This separates prediction for one step from recovery of all
future tests.
