# A closed replacement coordinate at every d≥5

Use the normalized top-density primitive of the [joint corner test](ramsey_three_stay_joint_corner.md). For K=Σ k_abc x^a y^b z^c homogeneous of degree d=n−3, set p=a+b+2 and q=b+c+2. Define

    w(a,b,c)=27−3d²+(d−6)q+(2d−3)p
             −4(d+3)(a+1)/p+2(d+3)(d−1)(c+1)/q,
    L_d(K)=Σ k_abc w(a,b,c)/(d²−9).

**Theorem.** For every d≥5, L_d is zero on the response of every feasible nested template and is one on the replacement graph. Consequently L_d(K(P)+λR_d)=λ over Q. This is a direct linear readout from the input response, not the result of eliminating a destination matrix. It holds regardless of any additional relations among nested columns.

## Certificate

The [checker and readout](ramsey_three_stay_replacement_readout.py) prove both identities with rational polynomial arithmetic. For the replacement, insert the six terms of R_d from the joint corner formula. The weighted sum before division is d²−9 as an identity in the indeterminate d. The coefficient weight of x^d itself is d²/(d+2). Thus scaling the unnormalized test to give x^d weight one produces exactly (d−3)(d+2)(d+3)/d² on R_d, as predicted by the finite eliminations. No assumption about stability of that pivot order is needed.

For a nested template with multiplicities i=(A,B,C), use the full cap expansion from the [corner proof](ramsey_three_stay_corner_reduction.md). Each term has cut tuple l, divided derivative orders e (each at most two), and signed bin polynomial with coefficient v at exponent j. It contributes weight v(−1)^|e| times the product of C(i_h,e_h) to the response polynomial at exponent

    ( j_s−1 + Σ_{h:l_h=s}(i_h−e_h) )_{s=1,2,3}.

Skip impossible derivatives, positive remaining exponents evaluated at a zero cut, and negative output exponents. These are the same rules that implement the normalized primitive in the joint test.

To verify the readout, partition each input multiplicity into 0,1,2,3,4, or 5 plus its own indeterminate. The three support decisions are constant on every resulting cell: a varying exponent starts at least three above zero after differentiation and the final shift subtracts at most one. The feasibility conditions (C≥1, B+C≥2, d≥5) leave 158 cells covering all orders. On each cell insert the output exponent polynomials in w and multiply by the binomial factors. Group terms by proportional affine denominators and divide their combined numerators exactly. The sum is the zero polynomial on each cell. This proves the identity on every multiplicity triple; it is not a finite-rank inference or a numerical interpolation check. The checker verifies zero remainders as well as the final polynomial equality.

## Scope

This isolates the star-plus-path test graph from the entire nested family on the three-stay critical layer. It does not recover the remaining nested weights or prove that the five-cycle history equality is the only relation at every order. The latter still requires independence of the retained nested corner columns. Replay: `python research/grothendieck/ramsey_three_stay_replacement_readout.py`.
