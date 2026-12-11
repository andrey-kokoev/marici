# Three stays: the unresolved part has bounded dimension

For d=n−3 take any signed nested-template polynomial P, with monomials X^a Y^b Z^c, a+b+c=d, c≥1 and b+c≥2. Let K be its normalized top density primitive (see [conventions](ramsey_three_stay_face_recovery.md)). The pair (K, corner data) determines P. The corner data consist of values and derivatives through order two in projective coordinates at six points:

    001, 010, 011, 100, 110, 111.

This is a bound **independent of the number of labels**. At most 26 rational numbers are needed: six at each of 001,011,111; three at 010,110 since P has factor Z; two at 100 since the only possible local monomials through degree two there are YZ and Z². At each point fix a nonzero coordinate at 1 and use the two remaining coordinates as local variables. Homogeneity supplies the radial derivatives. Thus the full nested critical matrix of size C(d+1,2)−1 has corank at most 26, or the better earlier bound at small d. This does not assert that the 26 data are independent in the kernel.

## Explicit inverse when the corner data vanish

Use the binary traces

    H(t,s)=P(0,t,s),       U(t,s)=P(t,t,s),       V(t,s)=P(t,s,s),
    D(t,s)=∂₂P(t,t,s),    E(t,s)=∂₃P(t,s,s),    F=H+U+V.

The value traces vanish to order three at t=0, s=0 and t=s, and D,E to order two there. These restrictions follow from the six zero corner jets. The normalized response is

    W = K + F(x,y)+F(x,z)+F(y,z)
      = P + V(x,z) + U(y,z)+V(y,z) + m D(y,z) + l E(x,z) + r E(y,z),
    m = 2x−x²/y,
    l = (x−y)(y/z−2),
    r = x³/(yz)−x²/z−2x²/y−xy/z+4x.

**Why this is the full response.** Use the three-cut cap expansion in the [interior proof](ramsey_three_stay_interior.md). In a mode with just one distinct positive cut, the evaluation point is projectively 001,011 or 111, with at most two exceptional leaves in total: a single tail cap at that cut includes all constrained types; unconstrained types have no exceptional leaves. The order-two jets therefore kill the mode. The all-zero mode gives zero. With two distinct positive cuts the free weights use two of x,y,z. A term in the multiplier not containing the third variable is discarded by the density primitive. Conversely, after retaining the third variable, the zeros of the binary traces at the axes ensure that no further monomial is discarded. The complete two-cut multipliers are the six value coefficients −1 (H at all three pairs, U at xy,xz, V at xy), and the three derivative coefficients m,l,r as displayed. With three distinct cuts the coefficient is the identity on P. The [integer expansion check](ramsey_three_stay_corner_reduction.py) verifies all nine multipliers, including signs, and compares with order counts on a mixed-face example. No order-dependent rank hypothesis is used.

**1. Recover F.** Put z=0 in the equation for W. P vanishes there; the face zeros of D,E remove even the simple poles. Only K(x,y,0)+F(x,y) remains, so F=−K(x,y,0). We can now form W.

**2. Recover the right coincidence face.** Put A(t,s)=W(t,s,s), B(t,s)=(∂₃W)(t,s,s). Differentiate before identifying the cuts in B. The corner zeros remove all traces and derivatives evaluated at equal arguments. Then

    A=2V+(s−t)E,
    2B−∂ₛA=(s−t)∂ₛE+(3−2t/s)E.

Multiply by s². The right hand side becomes ∂ₛ[s²(s−t)E]. Integrate from s=t to the requested s, then divide by s²(s−t). The lower endpoint fixes the integration constant without choosing a basis. Now V follows from A. These divisions are exact for data in the image.

**3. Recover the left coincidence face.** Subtract V(x,z)+V(y,z)+l E(x,z)+r E(y,z) from W to form W′=P+U(y,z)+mD(y,z). Put A′(t,s)=W′(t,t,s) and B′(t,s)=(∂₂W′)(t,t,s). Now

    A′=2U+tD,             2B′−∂ₜA′=3D+t∂ₜD.

Divide the t^j coefficient on the right-hand inversion by j+3 to recover D, including j=0. Then A′ gives U and W′ gives P. In particular K=0 and zero corner data imply P=0.

For prescribed nonzero corner data, take any feasible homogeneous interpolant with those data and subtract its response; apply the inverse to the difference. Such a lift exists for corner data coming from a feasible P. This proves uniqueness; it does not say which assignments of corner data are compatible with a given K. In particular one still needs those compatibility equations at K=0.

## Remaining gate

The [known eleven-template relation](ramsey_three_stay_nested_identity.md) gives at least one compatible nonzero corner vector for d≥5. It has a convenient fixed normalization: with Z=1 its first Y derivative at 111 is −2 for every d (sum coefficient times j−i in the eleven-term table). Thus one can subtract a unique multiple of the known relation to set this one corner coordinate to zero, leaving at most 25 unknowns. To finish the rank proof, show that its span is the entire compatible kernel, and check that the replacement graph is outside the nested image. It is now enough to check consistency using at most 26 unknowns, independently of d; the coefficients of those checks can still depend on d. A constant bound on missing directions is not an all-orders branch-separation theorem.
