# Four stays: two early-prefix obstructions and an induction certificate

**Result.** Through n=18 the five-cycle equality and two seven-label rules generate all relations among nonzero four-stay histories by appending letters. On these orders the reachable rank is C(n−1,4)−C(n−3,2)−n+2. The all-orders claim remains open. For every n≥9, two explicit nonbipartite tests supply two directions that no bipartite graph can supply. It suffices to prove saturation of the remaining bipartite tests.

## Upper bound and update

Write [w] for a reachable history population. Let A,B,C,D stand for [IIISSSS], [IISISSS], [IISSISS], [IISSSIS]. At seven the additional reductions are

    20[ISIISSS] = −37A+58B−12C+18D,
     5[ISISISS] = −29A+36B−4C+16D.

The [seven/eight-layer calculation](ramsey_reachable_word_basis.py) finds rank four at seven and rank nineteen at eight. The five-cycle relation can be extended by one more stay at any position from 7 through n. (A triangle-free six-prefix cannot have independence number two.) Together with the two seven-label rules followed by increases, these give n−4 independent relations on the formal candidate words; their eliminated histories are distinct. For a fourth stay at k≥7, the prior three stays must use positions from 2,…,k−1 excluding pairs starting at 2,3. Thus there are at most Σ(k=7…n)[C(k−2,3)−(k−4)] = C(n−1,4)−C(n−3,2)−2 candidates. Subtract n−4 to get the stated upper bound. To prove equality by induction from eight, it suffices to get h=C(n−2,3)−(n−4)−1 new directions at each order: h is the full reachable three-stay source rank. Insert an isolate to preserve the previous independent graph columns, then use the top joint density to detect h additional columns independently of all padded graphs, as in the [three-stay proof](ramsey_three_stay_strip.md).

## Product tests without constructing disjoint unions

Use independent uniform vertex times and four ordered cuts x,y,z,t. Divide each top-density monomial coefficient by the product of its four successor exponents, without any global sign. This is the normalized primitive used here. It is homogeneous of degree d=n−4. For a disjoint union, vertex-cover sizes add at every prefix, so its stay times are the sorted union of two independent stay-time lists. Thus its primitive is the **shuffle product**: multiply the two primitives at all order-preserving choices of their cut arguments and sum. The successor denominators factor because the cut arguments are disjoint. The other component can be a signed linear combination of graphs. This is a statement about critical tests, not a substitution of component totals for destination weights.

A star gives a nonzero multiple of any one-letter monomial of degree j≥1. The [two-stay theorem](ramsey_two_stay_strip.md) supplies every two-letter monomial of degree ≥2 with first exponent positive, using bipartite tests. The [three-stay theorem](ramsey_three_stay_dual_uniqueness.md) supplies every three-letter monomial of degree ≥4 with a≥1, a+b≥2, using bipartite tests (the three-center nested family and the star-plus-path replacement). At degree 3 use the actual bipartite six-vertex tests, not all five monomials. All ranks claimed here are over Q; using exact monomials in a finite-field independence certificate is legitimate since their realizability by signed graph combinations is over Q and their displayed coefficients are integral.

## Why two odd tests are necessary for a bipartite construction

Group a degree-d primitive by m=a+b+c, the total degree in the first three cuts, so the fourth exponent is d−m. The allowed monomials have a≥1, a+b≥2, giving h+1 before prefix relations. The m=2 part must come from a third stay at position five. At that prefix only a five-cycle is possible. Reordering the five vertices gives 60 orders each of IISSS and ISISS with the same suffix. Thus the pair of coefficients at (2,0,0),(1,1,0) is proportional to (−10,15) in the normalized primitive. In particular this part has dimension at most one, and is zero on every bipartite graph.

For bipartite graphs, m=3 can only come from a third stay at position six. Indeed a third stay at position k requires at least k−3 total powers in the first three cuts. For k=6 the degree-three term uses the constant-in-z term of (t−z) to the appropriate power. Group orders by their six-prefix set and fixed suffix. Every reordering of those six labels has the same suffix history. The resulting degree-three vector is a scalar multiple of the intrinsic three-stay primitive of that prefix; the fourth successor denominator is common. A bipartite six-prefix with cover size three has two color classes of size three. Conversely all such shapes can be tested with three outside masks on three independent centers. Exhausting multisets of three masks in 0,…,7 leaves 51 cases with cover size three. Their coefficient vectors have rank four and all satisfy

    −9 K[3,0,0] + 2 K[2,1,0] + 3 K[1,2,0] − 5 K[2,0,1] = 0

(with fourth exponent d−3). The [checker](ramsey_four_stay_critical.py) verifies the equality over Q, not just modulo a prime. Bipartite tests thus span at most h−2 directions.

For d≥5 use the following two disjoint-union columns (scale each star primitive to a monomial):

* Five-cycle times star of degree d−2: the m=2 component is (−10,15). Only placing the star last can contribute there.
* Five-cycle with a pendant leaf times star of degree d−3: the m=2 component is zero and the degree-three functional above returns **−30**. The star degree is at least two; placing it among the first three times gives early degree at least four. Placing it last exposes the six-vertex primitive unchanged.

Consequently these columns are independent modulo all bipartite responses at every n≥9. The conclusion is not that every individual nonbipartite response equals a sum of those two columns: to reach that conclusion modulo the bipartite image requires saturation of its rank bound.

## An all-orders lower bound for the bipartite part

There is also a polynomial-size subspace on which the new tests are provably independent at every order. Encode weights on the nested templates as a homogeneous polynomial P in four variables, with exponents their four leaf multiplicities. For d≥13 put

    P = X(Y−X)^4(Z−Y)^4(T−Z)^4 Q,    deg Q=d−13.

The degree-n homogeneous part of the joint survival polynomial of P is (−1)^d xyzt P(x,y,z,t). Here is the extension of the [three-cut difference proof](ramsey_three_stay_interior.md). Fix the four center bins and expand the cover-budget test at each cut by inclusion–exclusion. Paying for the r largest present neighborhoods leaves a cap on a tail of types: at cut s=1,…,4 it is s−1−r. For each type record its latest capped cut, or zero. The four records are nondecreasing. A zero first record evaluates X at zero without an X derivative; the factor X kills it. At a positive repeated record a common cap permits at most three exceptional leaves from the two equal-weight types together. Derivatives of combined order at most three cannot remove their fourth-power difference. The only surviving records are (1,2,3,4). At cut s the s-th center must now be present along with all its predecessors, and the cap must pay for the preceding s−1 centers. No alternative event can be selected in this term: it would constrain an earlier type later, or require paying more centers than allowed. Every cap is zero. The center choices contribute xyzt and the free leaf weights are −x,−y,−z,−t. This proves the identity.

The mixed fourth derivative is injective on these xyzt multiples. Terms with no last-type leaf do not have four stays and contribute no density. The other terms satisfy the suffix multiplicity requirements because of the (T−Z)^4 factor. Thus the bipartite critical rank is **at least C(d−10,3)** for d≥13. In particular, all but at most O(d²) of the required critical directions are proved without a finite-rank extrapolation. Summing these increments via isolate padding gives a four-stay reachable rank with leading term n⁴/24; this leading term does not imply the exact transition rule.

## Finite certificates and open problem

The bipartite tests used are the shuffle products (1+3 and 2+2 stays) and four-center nested graphs. For the latter, outside types have masks 1,3,7,15 on four independent centers. Require ≥1 leaf of mask 15, ≥2 among masks 7,15 and ≥3 among masks 3,7,15. Group vertex orders by the last vertex to evaluate the top primitive. For every n=9,…,18 these tests attain **exactly h−2** modulo 1009; the two odd tests raise this to h. Sample ranks:

| n | bipartite | after the two odd tests | required increment |
|---:|---:|---:|---:|
|9|27|29|29|
|10|47|49|49|
|12|109|111|111|
|14|207|209|209|
|16|349|351|351|
|18|543|545|545|

Nonzero minors imply the same lower bounds over Q. Padded-column induction and the word upper bound then give the claimed history presentation and strip rule through eighteen. The two incoming images have zero intersection there from n=8 onward: no mixed relation is needed. At n=7 the new relations occur inside the stay branch.

**All-orders reduction:** [prefix readouts and star insertion](ramsey_four_stay_insertions.md) explicitly separate d−3 independent bipartite shuffle directions from all nested templates. A [four-cut face inverse](ramsey_four_stay_faces.md) reduces the possible residual deficit from O(d²) to O(d).

**Coupled line recurrence:** the [two-stay shuffle propagation](ramsey_four_stay_paired_line.md) proves that, after the insertion subtraction, all three ordered binary value traces together have full rank 3d−5 for every d≥5. Their only compatibility is the common value when the cuts coincide. This does not settle derivatives or the full critical response.

**Splitting equal cuts:** holding all three value traces and the insertion readouts at zero, the two first normal derivatives on (s,s,t,t) together have rank 2d−5 for every d≥5. See the [endpoint propagation and seed proof](ramsey_four_stay_split_jets.md). This is a relative rank: those directions are invisible to the preceding value tests.

**Exact product rank:** [polynomial shuffle generators](ramsey_four_stay_product_rank.md) give the rank of all 1+3 and 2+2 bipartite tests at every order. With d=n−4, the required relative rank modulo these products is 2 C(m+2,3) for d=2m and (m+1)(m+2)(2m+3)/6 for d=2m+1. This is not the deficit after nested tests.

**Open:** do the nested graphs and the bipartite shuffle products span the kernel of the early-prefix tests for every d≥5? A dual proof can impose the shuffle equations first (sum a test weight over all insertions of the star exponent; likewise all 2+2 interleavings), then use the four-center cap equations. A defect of this test family would not itself be a new relation between histories. Replay: `python research/grothendieck/ramsey_four_stay_critical.py 9 10 11 12 13 14 15 16 17 18`.
