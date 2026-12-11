# Named pair attachments separate triangle-free parents

**Lemma (unrestricted triangle queries).** Let G be a simple triangle-free graph on a fixed named label set V. For every distinct u,v in V, permit the query: does attaching a fresh label to exactly u and v preserve triangle-freeness? The vector of answers determines the named contact relation. If names are transported by a specified bijection, equality of all corresponding answers is equivalent to that bijection being a graph isomorphism.

**Blade proof.** In the named exterior algebra let N_i be the occupancy projector for label i. On grade two, P_uv = N_u N_v restricted to that grade is the rank-one projector onto the blade e_u ∧ e_v. For the independent-blade projector K_G, the query answer (1 for yes, 0 for no) is the eigenvalue on that blade:

```
K_G P_uv = q_uv P_uv,    q_uv = 1 − 1_{uv is a contact}.
```

Indeed the parent is triangle-free, and the only possible new triangle uses the fresh label together with u and v. Consequently the contact projector on grade two is

```
I_2 − K_G|grade 2 = Σ_{unordered {u,v}} (1 − q_uv) P_uv.
```

The projectors are orthogonal and named. Thus any state that answers all these queries exactly must distinguish parents differing on even one named edge. Conversely the adjacency relation answers every query. This excludes a merger of distinct named graphs, not a shorter encoding of one graph.

**Scope.** The observable is triangle legality with the candidate pair supplied, including rejected pairs. This is not a separation theorem for numeric child counts alone, unnamed pairs, or the restricted order-19 continuation family. A rejection under combined degree, independence and distinctness constraints does not say which constraint failed. See [bounded-grade trace inversion](ramsey_bounded_grade_trace_inversion.md) for the distinct problem of recovering outside support multiplicities from hub-deletion traces.

**Open:** Do the allowed marked continuations in the actual six-hub branch separate parents, or is there a merger that also survives the next permitted move?
