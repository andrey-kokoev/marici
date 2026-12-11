# Recover the zero face and a first coincidence derivative

Use the [critical density coordinates and nested templates](ramsey_three_stay_interior.md), with d=n−3. The polynomial P of template weights is homogeneous of degree d. The following inverse works on the entire subspace

    P = (Y−X)(Z−Y)^2 Q.

It places no zero condition at X=0. Write K for the top survival polynomial after discarding monomials missing any of x,y,z and dividing by (−1)^d xyz. Thus K is read directly from the critical density: a term x^a y^b z^c is recovered from its mixed-derivative coefficient by division by the three successor exponents and the common sign. We prove injectivity for every d≥3, not just a check at specific orders.

## The inverse

Define H(y,z)=P(0,y,z), D(y,z)=∂₂P(y,y,z), and D₀(z)=D(0,z). Then

    K(x,y,z)=P(x,y,z)−H(x,y)−H(x,z)−H(y,z)
                +2xD(y,z)−(x²/y)[D(y,z)−D₀(z)].

The division by y is exact. Put A(t,z)=K(t,t,z) and B(t,z)=(∂₂K)(t,t,z), differentiating *before* identifying the two arguments for B. The factor (Z−Y)^2 makes H and its first derivatives vanish at equal arguments. Evaluate the display and its second partial derivative (derivative in the second argument, **not** order two):

    A = −2H + t(D+D₀),        B = 2D−D₀ + t∂₁D − ∂₁H.

Eliminate H to get 2B−∂₁A = 3(D−D₀)+t∂₁D. For each power t^j, j≥1, division of its coefficient by j+3 recovers the coefficient of D. Fix the remaining constant from D(z,z)=0: D is divisible by (z−t)^2. Now A gives H, and the display gives P. In particular a zero response on this space forces P=0. The constant here is fixed, not an undetected history direction.

## Derivation of the forward formula

Fix the bins of the three centers. Expand the union of admissible cover choices at each cut by inclusion–exclusion as in the interior proof. Let L be the three latest constrained cuts. The case (1,2,3) gives (−1)^d xyz P. For (0,1,2), (0,1,3), (0,2,3), respectively, the surviving multipliers on the undifferentiated face values are −xyz, xz(z−y), yz(y−x). Discarding monomials missing a variable and dividing by xyz leaves the three negative H terms. Two unconstrained types give zero since P(0,0,Z)=0 identically.

At 0<L₁=L₂<L₃ the undifferentiated value vanishes. The only derivative term is at (2,2,3): its multiplier is z(x³−2x²y+y³) on ∂₂P(−y,−y,−z). The derivative carries sign (−1)^(d−1). Discarding monomials missing a variable gives exactly the two D terms above. At L₁<L₂=L₃, L₂>0 (including L₁=0), only derivatives of total order at most one survive the cap expansion, so the squared difference kills them. At three equal positive cuts there are at most two exceptional leaves in total; the three coincidence factors suffice. The all-zero case is trivial. These exhaust the cut triples.

The [finite symbolic cap expansion](ramsey_three_stay_zero_face.py) verifies these multipliers with integer coefficients, independent of d. It enumerates four bins for each of three centers, all nonempty inclusion–exclusion choices at each nonautomatic cut, and placements of up to two exceptional named leaves per type. The latter coefficients multiply divided derivatives (in the surviving modes only first derivatives occur). Six direct order-count comparisons also check the signs, deletion of missing-variable terms and density normalization, including the D₀ correction.

## Rank and limit

This recovers C(d−1,2) independent critical graph combinations, since that is the dimension of degree-(d−3) polynomials Q. Discard graph monomials with C=0: they have no third stay and contribute zero density. All remaining tests have B+C≥2 by the squared difference. Injectivity proved above shows no dimension is lost. By density/test duality this is also a lower bound for the critical history matrix. Out of C(d+1,2)−1 required directions, **at most 2d−2 remain unresolved**. The old estimate was 6d−16 for d≥7; use the better bound at each order.

This inverse recovers template coefficients on a subspace, or dually the corresponding independent components of a history evaluation. It is not an inverse for an arbitrary history vector. What remains outside the subspace is the value trace on X=Y and the value and first normal derivative on Y=Z, subject to compatibility where the faces meet and to the feasible-template restrictions. No proof yet that the retained nested family misses exactly one direction for every order, or that the replacement graph detects it.
