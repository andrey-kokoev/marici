# Splitting either pair of equal cuts on the four-stay strip

**Theorem.** Set d=n−4≥5. On bipartite critical responses K, set all insertion readouts J_m and all three [ordered value traces](ramsey_four_stay_paired_line.md) to zero. At (s,s,t,t) put

    A = s(∂₂−∂₁)K,       B = t(∂₄−∂₃)K.

The attainable pairs (A,B) are **all** pairs of degree-d binary polynomials with A supported at s-exponents 2,…,d, B at 2,…,d−1, and A(1,1)=B(1,1)=0. The rank with the values fixed is **2d−5**. In particular these derivatives are independent information, not functions of the three value traces. Conversely there is no further obstruction visible in these two derivatives. This is not the rank theorem for the whole four-stay layer.

## Upper bound

Denote the 22,31,13 value traces by U,V,W. When all five traces are allowed to vary their coefficient weights will be denoted u,v,w,f,g respectively. On the monomial with exponents (a,b,c,e) the new trace contributions at index i=a+b are b−a and e−c. Thus g_d is not a coordinate. There are two common-value identities from U(1,1)=V(1,1)=W(1,1). At s=t=1 there are two more identities:

    A = U_s−2W_s,         B = d U−2V_s+U_s.

Here the subscript means differentiate the binary trace with respect to s before evaluation. These identities give independent null tests; subtract multiples to normalize any dual null test by v_d=w_d=f₂=g₂=0. The joint upper bound is 5d−10. Since the old value rank is 3d−5, equality proves the claimed *relative* rank. This uses the dimension of the image of the kernel of the value projection, not a sum of separate measured ranks.

## Endpoint certificate

The bipartite input columns are two-pair shuffles, star/triple shuffles, and nested templates. Subtract the explicit [insertion block](ramsey_four_stay_insertions.md) first. Nested columns already have J=0. For d≥16 consider the low indices ≤4 and high indices ≥d−4 of each allowed trace. There are 39 endpoints; after the four normalizations just 35 remain. The 35 columns listed in the [seed certificate](ramsey_four_stay_jet_seed.py) give a nonsingular square matrix on those endpoints, with no term outside them. Thus every normalized null weight there is zero. In particular we do not need to carry a free step height from one end to the other.

The proof of nonsingularity is polynomial. In each seed template three exponents are fixed small integers; the fourth is d minus their sum. For a shuffle row the only variable linear denominator factors for the normalized J_m contribution come from (a+b+2)(b+c+2)m², with (a,b,c) the first three output exponents. When subtracting the closing column, its additional denominator is (d+3)(d²−d−4); the m+2 in its star correction cancels with the numerator in 1/w(m,0,0). The extra derivative multipliers are affine. The checker clears the four possible linear factors per raw monomial using the fourth power of each distinct moving factor, plus the closing denominator. A safe degree bound for each cleared entry is 4 times the number of moving offsets plus 16, by direct multiplication in the displayed weight formula of the [readout](ramsey_three_stay_replacement_readout.md). All clearing factors are nonzero on the stated range. For a nested row use the full four-center cap expansion: at most three derivatives hit the varying multiplicity, so the coefficient has degree ≤3 and its moment degree ≤4. At d≥32 the fixed and moving supports cannot cross: the fixed small multiplicities sum to at most five, at most three exceptional leaves are drawn from the large type and there are only four centers. This also applies to complementary cut indices. Derivative/truncation decisions are then constant in the expansion. The checker evaluates the cleared polynomial rows at enough integers to reconstruct them, checking endpoint support as well. After harmless positive-domain factors are removed the determinant has degree bound 161. Its Newton coefficients at d=32 have one sign and its constant term is nonzero. This proves nonvanishing **for every integer d≥32**. The seed is also checked directly for 16≤d≤31. Smaller orders are covered below.

## Propagation to the middle

Increase the low range to j≥5 and decrease the high range to h=d−j. Permit the previous high boundary v_(h+1) to be unknown. The rule below forces every new entry except v_h to vanish. Write S=u_j+u_h and F=f_j+g_h. For a reduced two-pair column indexed by (a,b,c,e), shuffle (a,b) with (c,e) and subtract insertion columns. For a star column shuffle (a,b,c) with (e). The equations are obtained by adding b−a and e−c at index a+b for each word, alongside its value traces. In particular the subtracted star column of degree m contributes −2m to the first derivative weight at index m, zero to the second. This term matters in step 4.

1. Two-pair columns (1,1,j−2,h) and (1,h,j−1,0) give 3v_j=0 and 4u_j+3v_j=0. Column (j−1,0,h,1) gives 3w_h=0.
2. Use (j−1,1,h,0) and (2,j−2,h,0). Their equations reduce respectively to S−(j−2)F−h(f_h+g_j)=0 and S+(j−4)F−h(f_h+g_j)=0. Subtraction gives (2j−6)F=0. Hence F=0 and u_h=h(f_h+g_j).
3. Now (1,j−1,h,0) gives 3v_(h+1)=0 and (j,0,h,0) gives 3w_j=0. The coefficients of F in those rows are j−2 and −j respectively; their other unknown part is the combination already determined in step 2.
4. In (2,0,j−2,h) the only surviving term is 2j α f_j, where α=−(j−3)(j+3)(j+2)/(2j²) is the subtracted star weight. It is nonzero. Thus f_j=0 and g_h=0.
5. Use star columns (1,h,0,j−1) and (1,h−1,1,j−1). After the preceding steps they give −2h g_j=0 and 2u_h+2(h−2)f_h=0. Thus g_j=0, and combining with u_h=h f_h gives (2h−2)f_h=0. This kills f_h and u_h as well.

These rows do not use v_h. The [coefficient checker](ramsey_four_stay_split_jets.py) contains the unabridged ten rows and the raw interleaving rule; the equations above are identities in the two indices. At the last step j=ceil(d/2), keep the new low and high labels formally distinct during the calculation. In each row h designates the high part: a partial sum is marked high if it contains this part, and complementary sums have the opposite mark. Identifying equal numeric indices only adds their contributions. One can thus apply the same equations to the actual values, even when an old and a new label coincide. The last undetermined v_h is also a low value already fixed to zero. This proves the joint upper bound is sharp at all d≥16.

For 5≤d≤15 the checker verifies joint lower bounds modulo 1009 and hence over Q. With the value traces set to zero, the successive derivative ranks are 5,7,…,25. In particular at n=18 (d=14), two-pair shuffles alone have joint rank 52, adding the star shuffles gives 56, and four nested columns give the required 60. Subtract the value rank 37: the derivatives contribute 23 genuinely new directions there.

Replay: `python research/grothendieck/ramsey_four_stay_split_jets.py` and `python research/grothendieck/ramsey_four_stay_jet_seed.py`. The seed rebuilds its bin expansion from the source, not from a cached scan.
