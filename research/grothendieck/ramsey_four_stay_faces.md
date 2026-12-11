# Four stays: recover the three-variable faces of the nested tests

The nested-template corank is O(d), uniformly in d=n−4. This improves the O(d²) bound from the interior stencil. Together with the [insertion pivots](ramsey_four_stay_insertions.md) it reduces the unsolved part, but is not an all-orders exact rank formula.

Encode a signed combination of nested templates by the homogeneous polynomial P in four outside-type variables. Feasibility requires the last exponent to be ≥1, the last two to sum to ≥2, and the last three to sum to ≥3. There are h−1 such monomials, h=C(d+2,3)−d−1. Denote by K its normalized response using the conventional common sign that makes the full four-cut term P. **P is determined by K and its Taylor coefficients through order 6 normal to the lines of projective points with at most two distinct nonzero coordinate values.** Here “lines” means the closures of the loci obtained by assigning each of four coordinates 0,u or v, with u,v both used. The at most 25 such lines include specializations with one positive cut. On each line, through order 6 there are 28 possible normal monomials in two normal directions, with binary homogeneous polynomial coefficients of dimension at most d+1. Thus the corank is at most 700(d+1); the crude constant is not intended for small orders. The important bound is linear rather than quadratic. It suffices to prove that zero data and K=0 imply P=0.

## The cap equations

Use the [nested cap expansion](ramsey_four_stay_critical.md). Let L list the latest constrained cut of each leaf type. Terms with at most two distinct positive cuts evaluate derivatives of P at one of the stated lines. At any one latest cut, the largest selected tail there includes all types with that latest cut. At most three exceptional leaves in that group are allowed. Thus at most six derivatives occur in these terms (none for unconstrained types). The zero data kill them. Four distinct positive cuts give the identity P. We must invert the modes with just three distinct positive cuts.

For cut variables x₁,…,x₄ let omit_j denote the ordered triple that omits cut j. On triple arguments define H=P(0,−,−,−), U_i the value trace duplicating the i-th argument in positions i,i+1, and D_i the analogous trace of ∂_(i+1)P, for i=1,2,3. Set F=H+Σ U_i. The complete remaining expression has the form

    W = K + Σ_j F(omit_j)
      = P + Σ_{i=1}^3 Σ_{j≤i} [U_i(omit_j) + m_ij D_i(omit_j)].

The m_ij are explicit Laurent polynomials of total degree one, with at most a simple pole in any variable. To obtain them, retain the terms of the center/exceptional-bin multiplier containing the omitted cut, divide by the cut product and apply the derivative sign. Vanishing on the lines ensures there are enough powers of each of the other arguments to do this division without endpoint corrections. The [symbolic cap expansion](ramsey_four_stay_face_modes.py) verifies all 16 mode types: H before forming W has coefficient −1 for all omissions; each U_i has coefficient −1 only for j>i; for j≤i only the indicated first derivative occurs. The diagonal multipliers are

    m_11=2x₁−x₁²/x₂;
    m_ii=(x_(i−1)−x_i)(x_i/x_(i+1)−2) for i=2,3.

The routine modes() returns the off-diagonal multipliers too. They are subtracted only after their traces are known; their individual coefficients are not needed for the injectivity argument.

## Recovery

Set x₄=0. Feasibility gives P=0 there and all traces involving the last argument vanish to sufficient order to kill possible poles. Thus F=−K(x₁,x₂,x₃,0). Now W is known. Process i=3,2,1, subtracting all the displayed contributions of a recovered trace before the next step.

For i=3 or 2, identify cuts i,i+1 with s and let t=x_(i−1). Read A, the resulting W value, and B, its partial derivative in cut i+1 **before** identification. For j<i the trace has two equal arguments and hence vanishes along with the needed derivatives. The same holds for all remaining earlier traces. Thus A=2U_i+(s−t)D_i, and

    2B−∂ₛA=(s−t)∂ₛD_i+(3−2t/s)D_i.

Hold the unused third argument fixed. Multiplication by s² gives the derivative of s²(s−t)D_i. Integration from s=t determines D_i, then A gives U_i. For i=1 the leftmost multiplier instead gives A=2U₁+sD₁ and 2B−∂ₛA=3D₁+s∂ₛD₁. Divide each s^j coefficient by j+3. The remaining W is P. These statements are polynomial identities; they may first be evaluated at generic distinct nonzero cuts. In particular a zero K with zero line data gives zero P.

As a consequence the possible rank deficit of **all** the bipartite tests is O(d) as well (the nested tests alone have rank ≥h−1−700(d+1)). Summing critical lower bounds via isolate padding gives the proposed four-stay rank up to an O(n²) error, not necessarily exactly. The outstanding problem is compatibility of the binary line data with the remaining shuffle and graph equations, not another interior inversion.
