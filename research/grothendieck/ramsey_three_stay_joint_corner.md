# One corner test for the nested graphs and the replacement

Let d=n−3≥5. The critical induction requires C(d+1,2)−1 independent tests. Normalize a nested graph combination P by setting the coefficient of Y Z^(d−1) to zero. This coefficient is a first derivative at 001 and is d−3 in the [known relation](ramsey_three_stay_nested_identity.md). Thus the normalization removes exactly that relation without dropping any response. The joint question is whether K(P)+λR_d=0 implies P=0 and λ=0 for normalized P.

## Closed formula for the replacement response

Put k=d−2. The graph is a star with k leaves plus a disjoint four-vertex path. Give all vertices independent uniform times in [0,1]. Cover sizes add, so the three stay times are the sorted union of the two components' stay times. The star's cumulative distribution is t[1−(1−t)^k], with top density (−1)^(k+1)(k+1)t^k. In the path the second stay is at position four. The first pair is an edge in half the orders, so exactly twelve orders have stays at (2,4) and twelve at (3,4). Its top two-time density at u<v is 12u(v−u)+6u²=12uv−6u². Multiply the component densities and sum over the three places for the star. Integrating each monomial in the three cut variables and dividing by (−1)^(d+1)xyz gives the exact normalized density primitive:

    R_d = x^k(3yz−2y²) + y^k(3xz−2x²) + z^k(3xy−2x²).

This is independent of any fit to the corner matrix. Direct order-count checks use d=5,7,9.

## A linear residual with a known kernel

Extend the [zero-corner inverse](ramsey_three_stay_corner_reduction.md) to a linear map B on arbitrary response polynomials. In multiplying the face traces by rational monomials discard negative powers. For the right-face integration on a source monomial t^a s^b use the polynomial part of the quotient, Σ(j=0…b) t^(a+j)s^(b−j)/(b+3). At the end keep feasible template monomials only. All extensions agree with the proved inverse for zero-corner inputs. Let J be the map taking the six corner jets. Then the residual

    S(K) = ( K−K_forward(B(K)), J(B(K)) )

vanishes **exactly** on the responses of zero-corner polynomials. Necessity uses the inverse theorem. Sufficiency follows from the two components of S: B(K) itself is then a feasible zero-corner preimage. A zero-corner polynomial automatically satisfies the chosen normalization.

Choose monomial lifts whose corner vectors form a basis for the normalized corner space. Its dimension is at most 25. The required joint test is the independence of S(K_forward(lift)) for the lifts **together with** S(R_d). This gives at most 26 columns; the polynomial residuals may have more coefficient rows. Independence certifies the whole critical rank, since no zero-corner combination is lost. The forward transformation uses the direct finite expansion over all center-bin and cap choices, with divided derivatives on input monomials.

## Certified range and candidate last equation

The [checker](ramsey_three_stay_joint_corner.py) verified independence modulo 1009 at **every n=8,…,32**. All divisions in the inverse have denominators nonzero in that field at these orders. Independence there proves independence over Q. With the five-cycle and earlier n=6,7 base steps this establishes the exact strip ranks and transitions through n=32. At n≥11 in this range there are 25 lift columns and one replacement column.

**Update:** the [closed replacement readout](ramsey_three_stay_replacement_readout.md) now proves replacement separation and the predicted scalar in the x^d normalization for every d≥5. Independence of the retained nested columns is still open in general.

Original elimination observation: take lifts in ascending (X exponent,Y exponent) order and eliminate by least residual coefficient index, placing polynomial residuals before jet residuals. After the nested pivots have been used, the first nonzero replacement coefficient is at x^d. Its value matches

    c_d = (d−3)(d+2)(d+3)/d².

This matched **over Q** for every n=8,…,21 and for n=25,32, and modulo 1009 throughout n=8,…,32. This is a candidate identity for the *reduced* coefficient, not the raw x^d coefficient of R_d. Neither its equality to the displayed function nor the independence of the normalized nested lift columns has yet been proved for symbolic d. Both claims are needed. The replacement formula and the joint residual construction above do hold symbolically.

Replay from the repository root: `python research/grothendieck/ramsey_three_stay_joint_corner.py --orders 15 16 17 18 19 20 21`; add `--rational` for the exact reduced coefficients.
