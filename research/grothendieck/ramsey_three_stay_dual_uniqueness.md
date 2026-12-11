# Three stays: uniqueness of the dual readout and the closed transition

**Theorem.** For d=n−3≥5 the only linear test on the feasible critical response coordinates that vanishes on all nested templates is a scalar multiple of the [replacement readout](ramsey_three_stay_replacement_readout.md). Thus the nested responses span exactly its kernel, and the star-plus-path response supplies the missing coordinate. This closes the reachable three-stay strip at every n≥5, using the finite base cases below.

## Coordinates and seed

Write u(a,t) for the weight a dual test gives the coefficient of x^a y^(t−a) z^(d−t). Use 1≤a≤t≤d, t≥2. The first stay cannot occur at the first label and the second cannot occur before the fourth label. In the three-time density the first two runs of increases therefore give at least one factor x and at least two factors in x,y together; normalization of the primitive preserves these exponent conditions. The dimension of the ambient monomial space is h=C(d+1,2)−1.

Take a test that vanishes on every nested template. Subtract a multiple of the known readout so that u(d,d)=0; the weight of x^d is nonzero in that readout. We show u=0. Index a nested graph equation by A,T: its three multiplicities are A,T−A,d−T, with d−T≥1 and d−A≥2.

For d≥12, use the twelve equations A=0,1,2 and A≤T≤4. They involve just the following twelve unknowns after normalization:

    u(1,2),u(1,3),u(1,4),u(2,2),u(2,3),u(2,4),u(3,3),u(3,4),
    u(1,d),u(2,d),u(3,d),u(4,4)+u(4,d).

In that order of columns, and lexicographic order of equations, the determinant is **−240 d³(d−1)(d+1)**. Thus all twelve vanish. The [symbolic checker](ramsey_three_stay_dual_seed.py) forms these equations from the cap expansion with d=12+an indeterminate. Only the third multiplicity varies, with derivative order at most two; the determinant degree is at most 24. The checker evaluates it exactly at 25 distinct integers and verifies the displayed polynomial. This is polynomial identity verification with a proved degree bound, not extrapolation from layer ranks.

## Propagation

Set S(T)=u(T,T)+u(T,d). After the seed values are removed, the A=0,1,2 equations for 4≤T≤d−1 are

    2T u(1,T) − T u(2,T) − 2 S(T) = 0,
    (2T−1) u(1,T) + (1−T) u(2,T) − S(T) = 0,
    (2T−4) u(1,T) + (3−T) u(2,T) − S(T) = 0.

Subtract the last two and also subtract the first from twice the second. This gives 3u(1,T)=2u(2,T) and (2T−2)u(1,T)+(2−T)u(2,T)=0. Since T+2≠0 all three unknowns vanish. The same zeros needed at T=2,3 and d follow from the seed or normalization. In particular S(T)=0 for every 2≤T≤d.

Now fix 3≤A≤d−2. For A≤T≤d−1 the full equation reduces to

    u(A,T)−u(A,d)+(d−T) b_A=0,
    b_A=u(3,A+2)+2u(A,A+1)−u(A,A+2)−2u(A+1,A+1)+u(A+1,A+2).

The significant point is that **b_A does not depend on T**. The row u(A,T) is affine in T, including its endpoint at d. Put g_A=−b_A. Since S(A)=0,

    u(A,T)=(d+A−2T)g_A/2.

This description applies at A=d−1 as well: there are only two points on that row and their sum is zero. The seed u(3,d)=0 gives g_3=0, so the entire third row is zero. Substitute the affine description in b_A, now with u(3,A+2)=0. The result is

    (d−A+1)g_(A+1)=(d−A+2)g_A,    3≤A≤d−2.

Both factors are positive. Induction forces all remaining slopes and all entries of u to be zero. This proves uniqueness for d≥12.

**Verification of the two reductions.** The checker expands each nested row in the (a,t) coordinates, subtracts the stated equation and removes only coordinates already proved zero (including S(T) explicitly before the affine reduction). It works on multiplicities 0,1,…,5, or 6 plus an independent indeterminate. All cut and derivative support decisions are constant on each such cell. For all 236 applicable cells every remaining coefficient is identically zero. Coincidences of two output indices at specializations are harmless because evaluations add. This gives symbolically verified recurrences, not an assumption about pivots at future orders.

## Consequence for the layer rule

For d=5,…,11 the existing [square certificates](ramsey_three_stay_strip.py) at n=8,…,14 and the replacement readout give the same one-dimensional annihilator. For every d≥5, uniqueness and L_d(R_d)=1 therefore give the full h critical directions. The older finite certificates give full increments at n=6,7 also; the five-cycle supplies rank one at n=5.

Apply the [isolate-padding induction](ramsey_three_stay_strip.md): the critical directions add h independent columns modulo the padded preceding layer. Since the upper bound rises by exactly h, the rank is **C(n−1,3)−(n−3)−1 for every n≥5**. The only infeasible triples start with stays at 2 and 3. Among the others the sole relation is IISSS = ISISS followed by n−5 increases. For every n≥6 the stay-ending and increase-ending reachable images intersect only at zero; the seed relation at n=5 is internal to the stay branch. To update into the three-stay strip, append the appropriate arrow, replace either five-cycle representative by the chosen one, and sum weights. This is a history-state update, not a proof about arbitrary populations or the four-stay destination.

Replay: `python research/grothendieck/ramsey_three_stay_dual_seed.py`, `python research/grothendieck/ramsey_three_stay_replacement_readout.py`, and `python research/grothendieck/ramsey_three_stay_strip.py --through 14`.
