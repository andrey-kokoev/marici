# Homology of independence complexes and relative edge actions

Parents: GA-FILTER, LEM-ACT, LEM-PENT, LEM-FRONT and CAT-GATE. Standard simplicial constructions are applied to the named carrier. These are symbolic proofs and counterexamples, not a checker or a threshold result.

## HOM-ACT-01 — The primary tests concern chains, not only homology

Let I(H) be the independence complex of the core H: its faces are the independent core subsets. A nonempty face Y gives the coordinate blade f_Y in simplicial degree |Y|−1. Over a field, the augmented simplicial boundary is contraction by the covector taking value one on each named vertex. Independent faces are closed under deleting vertices, so this boundary restricts to I(H).

Thus α(H)≤K−1 iff C_(K−1)(I(H))=0. A forbidden independent K-set is a face; it need not determine a nonzero homology class. Similarly, triangle exclusion is the absence of degree-two chains in the clique complex of H. A filled triangle is contractible but still violates triangle-freeness.

For a named independent boundary A, the full conditional diagram is

    S ↦ I(H−N_H(S)).

For S⊆T, the complex at T includes into the complex at S. This is a contravariant diagram of chain complexes. Its maximum face sizes are exactly the conditional independence profile p_H(S). Passing to homology is a further loss of data; it is not automatically an adequate interface.

## HOM-ACT-02 — Edge installation gives a relative complex, not a chain projection onto survivors

Let xy be absent from H and let H'=H+xy. Then I(H') is a subcomplex of I(H), consisting of the faces not containing both x and y. The inclusion is a chain map. The coordinate projection that erases the removed faces is generally not a chain map: it kills f_x∧f_y, but the boundary f_y−f_x survives.

The correct object recording the removed faces is the relative chain complex C_*(I(H),I(H')). Put

    L=I(H−(N_H[x]∪N_H[y])).

Each removed face is uniquely {x,y}∪Z with Z a face of L. In the relative boundary, terms deleting x or y vanish; only deletion inside Z remains. Consequently, using augmented chains for L,

    H_j(I(H),I(H')) ≅ reduced H_(j−2)(L).

The degree shift is two because the removed faces include the two edge endpoints. The long exact sequence of the pair describes the resulting changes in homology. If the source already has a proved independence bound α(H)≤a, the residual graph has α≤a−2: any independent residual group can be joined to x,y in H. It is also triangle-free whenever H is.

This is an exact smaller-allowance predecessor relation. Without a proved source allowance, that allowance reduction cannot be assumed. No decision procedure for the full capacity problem follows from the long exact sequence alone.

## HOM-ACT-03 — Homology forgets the pentagon gain and can fail even as a boundary diagram

The independence complex of two disjoint edges is S^0*S^0, a four-cycle. The independence complex of C_5 is a five-cycle. Both have the homotopy type S^1, although the graph interiors have orders four and five and different boundary responses. Thus their ordinary homology does not explain the extra vertex or its admission conditions.

A stronger counterexample preserves the order, boundary degree data, and the entire boundary-indexed homology diagram. Take a boundary consisting of one point a, with no interior contacts in either piece. Use the same five named interior points 1,…,5:

    P: edges 12 and 34, with point 5 isolated;
    Q: edge 12, with points 3,4,5 isolated.

Both interiors have order five, and both have zero boundary degree contribution. Each independence complex is a cone because graph point 5 is isolated. Every conditional complex, at either S=∅ or S={a}, is that same complex, since there are no boundary contacts. Their reduced homology diagrams are both zero; their unreduced homology diagrams are also isomorphic, with one degree-zero field and identity restriction maps.

Yet p_P(S)=3 and p_Q(S)=4 at both coordinates. Glue the same permitted partner with boundary a and two interior points v,w, whose only edge is va. There are no cross-interior edges. At allowance five, the assembly with P has independence 3+1+1=5; the assembly with Q has independence 4+1+1=6.

Thus order, boundary degree, and boundary-indexed homology together are not a sufficient sealed-composition interface. This is a distinguishing continuation of exactly the declared type, so it refutes that proposed compression under CAT-GATE-04. It does not refute the full conditional independence profile.

## HOM-ACT-04 — Relative action homology can vanish while completions exist

Let T be the simplicial complex of triangle-safe action sets. Let B be its subcomplex of action sets leaving at least one required independence demand unmet. Legal batches index the relative chain basis of (T,B).

Having a nonzero relative chain group in some degree is exactly existence of a legal batch. Relative homology need not be nonzero. For example, take two available actions e,f, no conflict, and the sole demand to choose e. Then T is the full edge simplex on e,f and B is the vertex simplex on f. The legal batches are {e} and {e,f}. The relative boundary from the latter to the former is an isomorphism, so all relative homology vanishes.

This also gives cancellation of the relative Euler characteristic despite two valid completions. Acyclicity is not an exclusion certificate. Nonzero relative homology does imply that some relative chain group is nonzero, hence that a legal batch exists, but the converse fails.

## What remains useful

The correct working object is the named, boundary-indexed chain diagram, with maximum face size and realizing faces retained. Homology can be an additional obstruction or transport invariant; it cannot replace those data. In particular, the coordinate action projections from LEM-ACT are valid vector-space operators but do not automatically form maps of chain complexes.

The edge-link formula supplies a precise predecessor reduction: the effect of adding one edge is controlled homologically by an induced residual with two less independence allowance when the source allowance is known. A useful future bound would need to combine these relative pieces while retaining the actual face-size and boundary constraints. No claim of such a complete homological criterion is made here.
