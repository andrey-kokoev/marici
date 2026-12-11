# Selecting a low-contact restoration for a prescribed count pair

**Lemma (two-coordinate selection).** Let P be the named parent after deleting a retained hub c. Fix the hub neighbors A of c, and an independent deletion D in P; c is not deleted. Let L be the outside neighbors of c, with |L| at most two. Restrict to admissible L: impose the [one-hub restoration rule](ramsey_bounded_grade_trace_inversion.md), triangle exclusion and the other child conditions of the branch. The following test selects exactly which such L realize a prescribed pair (a*,b*) without constructing the child or counting its independent sets.

Write i for the independent-set count including the empty set. Set Q=P−A and Q'=P−(A∪D). The reference vector, before installing any outside contacts of c, is

```
v0 = (i(P)+i(Q), i(P−D)+i(Q')).
```

The reference need not be an admissible child. For each outside label j, form a vector v_j whose coordinates are the numbers of independent sets containing j in Q and Q', respectively. For distinct outside labels j,k define v_jk by requiring both labels. A coordinate is zero if a required label is absent. Otherwise it equals i of the corresponding graph with the closed neighborhoods of the required labels removed: take the required labels and choose the rest outside their closed neighborhoods. Outside labels are independent, so the pair is admissible in either graph where both remain.

| L | Exact target condition, with t = v0 − (a*,b*) |
|---|---|
| empty | t = (0,0) |
| {j} | v_j = t |
| {j,k} | v_j + v_k − v_jk = t |

**Proof.** Independent sets omitting c contribute the fixed parent counts. Those taking c must omit A and avoid L, both before and after D. For one contact, subtract the sets containing its endpoint. For two, subtract the two endpoint counts and add back those containing both. The two coordinates use the same marked endpoints. These corrections are also the traces of the occupancy projectors N_j and N_j N_k on the parent independent-set blades of Q and Q'. No higher occupancy grade is needed for |L|≤2.

For a fixed baseline, take the target set to be its hole list in the established coordinate range. The surviving L give a new pair relative to that baseline exactly when their correction belongs to the reference vector minus that list. This calculates the correction from parent data; it does not assert that a hole is attained. For the order-19 application the range and the requirement that some low hub be retained must be established separately.

**Diagonal shortcut.** If D⊆A∪L then Q−L=Q'−L. The same increment is added to both parent counts, so a*−b*=i(P)−i(P−D) is necessary. It is not sufficient: the first coordinate must still match. This shortcut does not apply to arbitrary D.
