# Ramsey research objective

**Question:** What structure determines how we can construct, change, observe and recover a contact configuration?

**Answer:** Investigate the general rules for these operations and the relations between them. Use particular configurations to identify a rule, distinguish two hypotheses or find a counterexample.

**Do not set a finite bound for any finite collection of cases as a research objective.** This includes a bound for one parent, a catalogue, a cover or a coordinate domain. Do not use exhaustive search or optimization to pursue such a bound. A numerical result does not replace an explanation of the operation that produced it.

Before a computation, state the general question and how the possible results would distinguish the alternatives. After the computation, separate the observation from the general claim. Apply the [local research rules](AGENTS.md) and use the definitions in [the contact language](contact_language.md).

**Unanswered:** How are contact duality, structural change and independence of transformations related? The three investigations below suggest this question. They do not establish a common theory.

## Three lines of investigation

| Structure | Question | What the record establishes |
|---|---|---|
| [Contact duality](ContactDuality.agda) | How are construction and observation related? | For a decidable upward family F on V, define D(F)(S) = not F(V minus S). Applying D twice recovers membership in F. Construction and observation use the same form of test, with different families and different meanings for S. |
| [Structural change](Delta.agda) | What can we recover from the change that an addition produces? | For a fixed ordered parent, the labeled triangle changes determine all clique changes of higher order. Counts alone do not give this result. Recovery of the incoming row is a separate question. |
| [Exterior face rings](contact_language.md#exterior-face-rings-and-contact) | Which changes can we make independently? | Fix a background row. A set of flips is independent here if every subset gives a legal row. Minimal forbidden sets give the monomial relations. The grade counts need not determine whether two rows can coexist. |

A legal addition is not necessarily a reversible move. For a proposed move, specify the full source and target states. Check recovery in each direction separately. In particular, recovering a family of answers need not recover the marked graph or the chosen row.

## Research trajectory: 12 December 2026

Times are local file modification times (CST, UTC−06:00). They indicate when the work was recorded, not when an idea first occurred. The table includes changes of direction. It is not a task list.

| Time | Investigation | Question or result |
|---|---|---|
| 09:48 | Contact readers | Can existing contacts determine successive rows? |
| 09:55 | Diagonal tour and abstractions | Separate branch choice, contact restrictions and loss of parent information. Test the marked route in both directions. |
| 10:16 | Forced growth | Can the existing structure determine growth without a target order? |
| 10:21 | Unmarked replay | Can we reconstruct the parent and rebuild the child after relabeling and removal of marks? |
| 10:28–10:31 | Alternative routes | Can a configuration identify its construction history and direction? |
| 10:39 | Single construction path | Can we construct the configuration without supplying the destination? |
| 10:40–10:42 | Contact components | Which legal states can we connect by changing one contact at a time? |
| 10:45–11:05 | Restrictions and repair | Which local changes cause an obstruction? Can another change remove it? |
| 11:13 | Diagonal law | Which necessary conditions follow from the contact rules? |
| 11:16–11:32 | Growth and retention | How does a local choice affect subsequent construction? |
| 11:46–11:47 | [Contact](Contact.agda), [extension](Extension.agda) and [embedding](Embedding.agda) | Define the ordered state, the test for a legal addition and the contacts a copy must preserve. The inverse laws for ordered rows use a source that includes the chosen row. |
| 11:56–12:02 | [Restriction dependence](ContactDependence.agda) | A selection from set differences characterizes independence of a restriction. |
| 12:05–12:08 | [Saturation](Saturation.agda) and [transversal update](TransversalStep.agda) | Minimal hitting sets characterize the absence of a legal addition. How do those sets change when we add a site? |
| 12:11–12:17 | [Forecast](Forecast.agda) and [equivalent futures](LiveFutures.agda) | Which clique data predict a plan? Different labeled configurations can admit the same future plans. |
| 12:18–12:24 | [Pair observation](PairObservation.agda) and [visibility](Visibility.agda) | Tests on isolated pairs recover contacts. Removing an old site can make a previously hidden difference observable. |
| 12:29 | [Contact duality](ContactDuality.agda) | One form of test describes construction and observation. |
| 12:31–12:32 | [Family growth](FamilyGrowth.agda) and [pair tables](PairRoundTrip.agda) | Describe how a family and its dual change. For realizable pair tables, both inverse laws hold pointwise with unchanged marks. |
| 12:39–12:54 | [Changes](Delta.agda) and [recovery](FourRecovery.agda) | Distinguish recovery of higher clique changes from recovery of the incoming row. |
| 12:59–13:00 | [Continuation](Continuation.agda) | Shared cliques of the old sites determine which mutual colors two legal additions can use. |
| 13:07–13:08 | [Triangle supports](TriangleBasis.agda) | A dominating family of supports preserves the shared-triangle test. This reduction need not preserve the full state. |
| 13:14–13:16 | [Partner growth](PartnerGrowth.agda) | How does the compatibility test itself change after an addition? |
| **13:16–13:33** | **First change of objective** | The work shifted from the evolution of compatibility to a search for numerical bounds through slot coloring. |
| 13:42–13:59 | Catalogue and local tests | The search focused on particular parents and subsets. |
| 14:03–14:13 | Assignments and signatures | The search tested partitions against a prescribed total cost. |
| 14:21–14:23 | Competition graphs | Why do incoming rows compete for the same assignment? |
| 14:26 | Exterior algebra | Can exterior products represent contact conflicts? |
| 14:32–14:36 | Triangle families | Can common triangles distinguish the two sides of a competition graph? |
| 14:43 | Marker coordinates | Can triangle incidence supply coordinates? |
| 15:58–15:59 | [Boolean cubes and exterior face rings](contact_language.md#exterior-face-rings-and-contact) | Which coordinate changes are independent? Which products are forbidden? What contact information does this representation omit? |
| **15:59–16:27** | **Second change of objective** | The work shifted from the algebra of independent changes to a finite classification of coordinate domains. |
| 16:36–16:45 | [Coordinate comparison and exchange](coordinate_capacity.md) | Which restrictions change when coordinate 16 replaces coordinate 7? This comparison concerns one parent. |
| 16:58 | [Face deletion](coordinate_capacity.md) | The work optimized a subset subject to a numerical restriction. Do not continue this as a research objective. |

## Where the investigations meet

From 12:29 to 13:16, the work connected construction, observation and the changes that an addition produces. From 14:26 to 15:59, it investigated how to represent independent changes. The later work also exposed a limitation: the legal flips at a background do not by themselves describe all contacts with other backgrounds.

**Unanswered:** If two backgrounds admit the same labeled sets of independent changes, which observations can still distinguish them? What information about the changes must we retain to predict the effect of a subsequent construction?
