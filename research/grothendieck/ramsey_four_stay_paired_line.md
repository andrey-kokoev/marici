# Four stays: a joint endpoint recurrence on three ordered cut lines

**Theorem.** Fix d=n−4≥5 and first subtract the [d−3 insertion columns](ramsey_four_stay_insertions.md) so all J_m vanish. For the resulting bipartite *response* K the following three binary value traces together fill their entire allowed space:

    22: K(s,s,t,t),       31: K(s,s,s,t),       13: K(s,t,t,t).

Their minimum powers of s are 2,3,1 respectively, and the three values at s=t must agree. These are the only conditions on these three traces. The joint rank is **3d−5**, not three separate ranks added without checking their intersections. The proof uses only two-stay shuffle products and nested graphs. It is not a statement about all the normal derivatives of K or the corner data of a preimage P.

## Raw equations and removal of the earlier pivots

Use e_i=s^i t^(d−i). The shuffle of (a,b) and (c,e), with a,c≥1 and both component degrees at least two, has the trace triple

    (e_(a+b)+e_(c+e)+4e_(a+c), 3e_(d−b)+3e_(d−e), 3e_a+3e_c).

Use the [three-stay weights](ramsey_three_stay_replacement_readout.md) w. Last exponent e exposes the three interleavings of (a,b) with (c); their combined weight divided by w(m,0,0) at m=a+b+c is

    f(a,b,c) = (c−1)(b−a)(m+3)(m+2) / [m²(a+b+2)].

This follows by substituting in w; the checker verifies the cleared polynomial identity. Subtract f times the star column if e>0 and m≥4, and do the same with the two pairs exchanged. Finally subtract the known closing column to kill J_d. The three traces of the star column at degree m are (2e_d+2e_m,3e_d+e_m,3e_m+e_(d−m)); those of the closing column are (e₂+e_(d−2)+4e_d,6e_d,3e₂+3e_(d−2)). These formulas specify a linear equation on the three traces with no graph enumeration.

## The recurrence for dual tests

Let u_i,v_i,w_i be test weights for lines 22,31,13 (here the subscripted w_i is a line weight, not the three-stay readout). For d≥6, two-stay shuffles after subtraction have precisely four null tests:

* the two comparisons of total coefficient sums (equality at s=t);
* extraction of w-line output coefficient at i=d (the pure x^d monomial is absent);
* the moment with weights u_i=6i+d, v_i=−4i, w_i=−4i.

To check the moment, substitute in the raw trace triple; it is zero term by term after summing the six interleavings. It is zero also on both kinds of subtraction column. The four tests are independent: subtract their multiples to normalize v_d=w_d=w_(d−1)=w_(d−2)=0 (the first two constraints give independent constant offsets and the moment has a nonzero w slope).

For d≥16 take the endpoint indices i≤4 or i≥d−4. There are 24 allowed weights there. After the four normalizations, the 18 two-stay equations in SEED in the [checker](ramsey_four_stay_paired_line.py) determine all endpoint weights except two. Here is their precise form. One is the still free value v_(d−4); the other, with scale w₄, is the step pattern

| | low | high |
|---|---:|---:|
| u | −7/4 | −1/4 |
| v | 1 | 0 |
| w | 1 | 0 |

Each seed row has one designated large exponent; every index in its traces is high exactly when it contains that exponent. The step evaluates a single word according to the position of this distinguished letter, with positional weights (−1,3,−3,1)/4. For a two-pair shuffle a first letter has position counts (3,2,1,0) and a second letter has (0,1,2,3); both give zero. The subtracted star column has a distinguished star (uniform position) or a distinguished first letter of its triple (position counts 3,1,0,0), again giving zero. The closing column works as a two-pair shuffle. No seed row uses v_(d−4) with nonzero coefficient (if that index occurs as the complement of a small last exponent 4, direct substitution in the seed list verifies its absence). Thus both parameter directions are solutions on this restricted seed. Remove their two columns. The remaining 18-by-18 matrix has nonzero determinant for all d≥16. The exact certificate clears each row by the positive factor

    (d²−d−4)(a+b+c)²(a+b+2)(a+c+e)²(c+e+2).

The resulting entries are polynomials of degree at most 16 (substitute f; its m+2 factor cancels in the closing correction). Each index is fixed or d minus a fixed offset; the ranges do not cross here. The checker verifies the support and computes the cleared determinant at 18·16+1 consecutive integers. All nonzero Newton coefficients at d=16 have the same sign, including the constant term. The degree bound proves nonvanishing at every later integer, not just those sampled.

**Propagation step.** Increase the low range to j and extend the high range down to h=d−j. Start at j=5. Subtract the same step pattern formally, keeping high and low labels distinct until their values are matched. The old weights are zero except possibly v_(h+1). The following are the equations on the new entries; the free value v_h need not occur. The left column gives the two pairs, concatenated for brevity. In each row h is the designated large exponent.

| (a,b,c,e) | new part of the row |
|---|---|
| (j,0,h,0) | u_j+u_h+3w_j+3w_h |
| (1,j−1,h,0) | u_j+u_h+3v_(h+1)+3w_h |
| (1,h,j−1,0) | 4u_j+3v_j |
| (j−1,0,h,1) | 3w_h |
| (j−1,1,h,0) | u_j+u_h+3w_h |
| (2,0,j−2,h) | (4−2f)u_j+(3−f)v_j−f w_h−3f w_j |

Here f=f(2,0,j−2)=−(j−3)(j+3)(j+2)/(2j²), nonzero. These entries come directly from the raw equations and subtractions above; the closing correction has only old indices. Each row still kills the formal step by the same distinguished-letter count. Rows 4,5,1,2 give w_h=0, u_j+u_h=0, w_j=0, v_(h+1)=0. Rows 3 and 6 then give both 4u_j+3v_j=0 and 2u_j+v_j=0, so u_j=v_j=u_h=0. Only v_h stays free. At j=ceil(d/2) a low and high w index coincide. The actual value cannot be both the step scale and zero; hence the scale is zero. The last unresolved high v is also a low v, already determined. This proves that no fifth test survives. For 6≤d≤15 direct modular lower bounds plus the four explicit tests give the same rank 3d−7.

## Two nested graphs finish the value traces

The two comparisons of sums must always hold. The pure-coefficient and moment tests, however, are not forced on nested graphs. Take K_(4,d) (complete bipartite) and the graph obtained by removing one edge. They are nested, hence already have all J_m=0. In the common sign convention (−1)^d their pure x^d coefficients are −24 and −18. Their 2-by-2 determinant on the pure coefficient and moment is positive: its Newton coefficients at d=7 are 39384, 32040, 14400, 3312, 288. This is a polynomial proof: in the nested cap expansion only one leaf multiplicity varies, at d or d−1. The derivative order for that type is ≤3. Hence every cap coefficient has degree ≤3, multiplying a moment by an affine index raises this to at most four. For d≥7 the pure coefficient extraction and truncation decisions are constant on each term: an exponent containing the growing count stays positive after all subtractions. Thus four samples certify each constant pure coefficient and five samples certify the determinant polynomial. The separate d=6 determinant is nonzero as well. At d=5 the residual two-pair rank is only five; a small modular test with the nested family gives the full target rank ten. All numerical base cases use no shape catalogue.

**Limit.** This settles the value matching on the three ordered two-cut lines, not on every zero-coordinate or permuted line, and not for derivative data. The earlier O(d) corank bound concerns jets of *input* template polynomials; a surjective projection on these *output* traces does not by itself turn that global bound into O(1). What it rules out is a missing direction detectable by these three values alone. Replay: `python research/grothendieck/ramsey_four_stay_paired_line.py`.
