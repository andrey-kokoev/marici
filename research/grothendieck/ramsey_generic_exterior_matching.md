# Generic exterior maps implement the matchable-set interface

Source machinery: Hestenes–Sobczyk, Clifford Algebra to Geometric Calculus, section 3-1, printed p.66 (PDF p.84): an outermorphism represents the minors of a linear transformation. The Ramsey application below uses the previously proved interface in ramsey_finish_matching.md, not an attribution of the Ramsey statement to the book.

## THR-14. Generic minors give exactly the matching state (proved)

Fix a triangle-free named core H with α(H)≤K−1, d independent arms with independent supports S_i, and d≤K. Include s=K−d universal slots as well as the arms. Over the rational function field Q(x_iv), give each allowed slot–vertex incidence a distinct indeterminate. Let e_v be the core basis and a_i the slot basis, and put F(e_v)=Σ_{i accepting v}x_iv a_i. An independent core set T is matchable to distinct slots if and only if the exterior image Λ^{|T|}F(e_T) is nonzero. Its coordinates are minors. Each matching gives a distinct monomial in a determinant; no other matching can cancel it. Thus the nonzero coordinate-blade images are precisely the existing matchable-set state. The join is legal iff every independent coordinate blade has nonzero image. This is not injectivity on their span.

A new arm S appends a fresh slot a and a linear functional λ(e_v)=y_v for v∈S, zero otherwise. For T=(v₁,…,v_r),

    Λ^r F'(e_T) = Λ^r F(e_T)
       + a ∧ Σ_{j:v_j∈S} (−1)^{j−1} y_vj Λ^{r−1}F(e_{T\{v_j}}).

The old and new-slot parts have disjoint coordinate support. Within the new part the y_vj are independent of each other and all old variables. Hence the image is nonzero exactly when the old image is nonzero or at least one old deletion image in the displayed sum is nonzero. This derives the previously established update without expanding full contact assignments.

## THR-15. Unit incidence coefficients preserve the matching criterion (refuted)

Use the critical join of C₄ ⊔ K₂. Let A={u,v}, B={w,z} be its square shores and xy the isolated edge. The four supports are A∪{x}, A∪{y}, B∪{x}, B∪{y}. With every permitted coefficient set to one, F(e_u)=F(e_v)=a₁+a₂, so their wedge vanishes. But {u,v} is independent and has a matching to slots 1 and 2. With generic coefficients the coefficient of a₁∧a₂ is x_1u x_2v−x_2u x_1v, a nonzero polynomial. This is a failure of that specialization, not of the join.

## Consequence: circuit obstruction criterion

The generic columns define the transversal matroid of the slots. The join fails exactly when some matroid circuit is an independent set of H. Proof: a failed independent set contains a minimal dependent subset, still independent in H; conversely an independent circuit is a failed set. Equivalently, every matroid circuit must contain a core edge. This moves attention from all independent sets to minimal matching failures, but does not prove a bound on their number or size.

## Scope

The generic matrix stores the original incidences and does not yet compress them. Polynomial expansion can be larger than the combinatorial state. Testing single basis-blade images must not be replaced by rank on their entire span. No new Ramsey bound or closed formula for E_K follows from this representation alone.
