# Independence filters and the first Plücker obstruction

Parents: LEM-BLADE, LEM-ACT, LEM-PENT, LEM-FRONT and CAT-GATE. This tests a proposed representation, not a Ramsey threshold. The matroid characterization and alternating-form facts are standard; their role here is to state a sharp limit on absorbing graph independence into one exterior map. Symbolic proofs only; no checker or search was run.

## The proposal being tested

Can the actual independent-set filter be replaced by one linear assignment x↦v_x, with nonzero coordinate wedges exactly for independent core groups? This is stronger than retaining the support-incidence map and an explicit graph filter, which remains valid.

Two questions must be separated:

1. Can some choice of vectors reproduce the zero/nonzero independence pattern?
2. Does filtering a supplied generic incidence form preserve its actual coefficients as a decomposable form?

The second is stronger. Even a representable zero pattern need not preserve decomposability with the supplied coefficients.

## GA-FILTER-01 — One exterior representation detects all independent groups only for clique components

Let H be a finite simple graph. There exist vectors v_x over a field such that, for every vertex subset Y,

    ∧_(x∈Y)v_x≠0 iff Y is independent in H

exactly when H is a disjoint union of cliques. For triangle-free H, these are precisely edge components and isolated vertices.

Proof of necessity: each singleton is independent, so every v_x is nonzero. An installed edge xy forces v_x and v_y to be parallel. If xy and yz are edges, parallelism forces v_x and v_z to be parallel, hence xz must also be an edge. Adjacency is therefore transitive along paths, and each connected component is a clique.

For sufficiency, assign one independent basis vector to each clique component and give that vector to each of its vertices. A wedge survives exactly when it chooses at most one vertex from each component.

This is the usual characterization of graph independent sets that form a matroid. It rules out the proposed single-map reduction for every triangle-free core with an induced three-point path, not just for selected large examples. It does not rule out a separate projector, multiple maps, or richer exterior modules.

## GA-FILTER-02 — A pentagon forces a degree-two Plücker defect for every faithful weighting

Use the actual five-cycle 0—1—2—3—4—0 and dual coordinate vectors z_i. Its independent pairs are exactly 02,03,13,14,24. A two-form recording those pairs without losing any witness has the form

    θ=a z_0∧z_2 + b z_0∧z_3 + c z_1∧z_3
       + d z_1∧z_4 + e z_2∧z_4,

where a,b,c,d,e are nonzero. Every decomposable two-form obeys the Plücker identity

    θ_01 θ_23 − θ_02 θ_13 + θ_03 θ_12 = 0.

Here its left side is −ac, which is nonzero. Thus θ is not decomposable for ANY faithful choice of these coefficients. This is a structural zero-pattern obstruction, not an unfortunate numerical specialization.

It applies to the actual support construction in CONSTR-PENT-01. Every independent pair there has a support matching. Start with its generic incidence map L, take two generic covectors on arm space, pull back their wedge, and filter by independent core pairs. All five retained coefficients are nonzero over the field of independent formal variables, so the same Plücker defect occurs. The auxiliary covectors are formal probes, not new contacts.

Use degree two for this test. At a completed legal K-frame, the independent K-core-set operator is already zero; testing its decomposability alone would hide the lower-grade structure.

## GA-FILTER-03 — Exactly two simple forms suffice, but they are not two graph pieces

Over characteristic zero, θ from GA-FILTER-02 has alternating rank four. The four-coordinate Pfaffian above is nonzero, giving rank at least four; an alternating form on five coordinates has rank at most four. Its least number of decomposable two-form summands is therefore two.

An explicit decomposition is

    θ=(z_0−(e/a)z_4)∧(a z_2+b z_3)
      +(z_1+(eb/(ac))z_4)∧(c z_3+d z_4).

Expansion verifies the identity. The two summands contain opposite coefficients on z_3∧z_4, which cancel. That pair is an installed cycle edge and must be absent from the independent-pair form.

Consequently these summands cannot be interpreted as two independently admissible graph components. They are an algebraic representation of one named witness relation, and their coefficients are coupled. An exterior decomposition is not automatically a sealed carrier factorization or an additive capacity decomposition.

## Calibration: matching cores have a weaker coefficient obstruction

For two edge components 01 and 23, the independent-pair zero pattern is representable, for example by the decomposable form (z_0+z_1)∧(z_2+z_3). But filtering a generic decomposable form by deleting its 01 and 23 coordinates generally destroys its Plücker identity: the remaining expression equals the negative of the original nonzero 01·23 product.

Thus one cannot change generic incidence coefficients merely because the graph's independence pattern has some other linear representation. Full supports, incidence-map coefficients, and the graph-independence pattern have different roles. The pentagon obstruction is stronger: no nonzero reweighting of its independent-pair coordinates removes it.

## Consequence for the capacity programme

The question of single-map compression is now resolved sharply. In triangle-free cores, only matchings and isolated vertices admit a linear realization of the entire independent-set pattern. The pentagon gain already requires a nondecomposable pair relation, and its smallest algebraic decomposition involves cancellation rather than independent carrier pieces.

What remains possible is a proof using explicit occupancy filters, conditioned tensor factors, or coupled sums of exterior forms with named witnesses retained. Any upper-bound argument based on such a decomposition must prove a valid inequality for the coupled terms; it may not add their capacities as if they were independent components.

No bound on the number of necessary summands for arbitrary predecessor cores, no universal sharp capacity law, and no new Ramsey threshold is established.
