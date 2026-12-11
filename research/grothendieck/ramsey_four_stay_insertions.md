# Four stays: separate an entire block by star insertion

Let d=n−4≥5 and h=C(d+2,3)−d−1. The [four-stay rank gate](ramsey_four_stay_critical.md) is to get h−2 independent bipartite critical directions. We give d−3 explicit independent directions in the bipartite **shuffle** span modulo the whole nested family, with a triangular coefficient readout. This holds at every order, not just the checked layers. Below, nested graphs are bipartite chain graphs: the neighborhoods on either side are nested. Use the normalized critical polynomial K (integrate the top joint density and divide by the product of the cut coordinates). A common sign at a fixed degree does not affect the tests.

## Readouts from three-stay prefixes

Let K_m(x,y,z)=[t^(d−m)]K(x,y,z,t), and let W_m be the unnormalized [three-stay readout](ramsey_three_stay_replacement_readout.md), with weight w(a,b,c), a+b+c=m. Define J_m(K)=W_m(K_m), for 4≤m≤d. **Every J_m vanishes on every four-center nested template.** In fact it vanishes on every bipartite chain graph with four stays.

First extend W_m's zero identity from three-center nested graphs to *all* three-cover chain graphs of order m+3. An isolated vertex kills the top density. Otherwise choose a minimum cover. If it is all on one side, this is a three-center nested template. If it splits across the two sides, exchange sides so the split is 1+2. Each center has an outside neighbor by minimality. Every opposite pair of centers must be adjacent: otherwise their respective outside neighbors give an induced pair of disjoint edges, impossible in a chain graph. Thus the centers have edge masks 3 and 5, and the three outside types can be named 1,2,6, because the outside neighborhoods on the two-center side are nested. These new templates also evaluate to zero. The [polynomial identity checker](ramsey_four_stay_insertions.py) expands the cover events for the internal edges and non-nested masks, and checks all 196 multiplicity cells over Q (each count is 0,1,2,3,4 or 5 plus an indeterminate). It also checks the degree-four base of the original nested identity. This extension is needed: an induced three-cover prefix need not have its minimum cover on one side.

To pass to four stays, condition on the prefix B at the fourth cut t. Only prefixes with cover size at most three contribute to the joint survival probability. Its degree-n part is

    t^n Σ_B (−1)^(n−|B|) F_B(x/t,y/t,z/t),

where F_B is the three-cut survival probability. The homogeneous degree-(m+3) part of F_B is the sum over induced (m+3)-subsets of B of their **top** three-cut survival parts. To see this, give each label its own retention variable; the resulting function is multiaffine, and restricting the surviving labels to a subset gives the same probability on its induced graph. Extract terms supported on exactly m+3 labels and then set all retention variables equal. Terms missing a cut are discarded by integration normalization (equivalently take the mixed derivative first). Prefixes of cover size less than three have zero mixed third derivative. All remaining induced subsets are three-cover chain graphs, for which W_m is zero. Extraction from the normalized four-cut primitive differs only by a common scalar on the m-slice. This proves J_m=0 on the nested family.

## Insertion gives the pivots

Use the bipartite three-stay result to realize x^m as a signed graph combination for every m≥4. Shuffle its exponent word (m,0,0) with the one-letter star of degree d−m, for m=4,…,d−1. Inserting the star last gives (m,0,0,d−m); every other insertion gives fourth exponent zero. Thus J_m on this column is **m²/(m+2)** and all J_i with i<d and i≠m vanish. No inversion across degrees is required.

For the last pivot shuffle the two two-stay monomials (2,0) and (d−2,0). Every last exponent is zero. The preceding triple is (2,d−2,0) or (d−2,2,0) with multiplicity two each, or (2,0,d−2) or (d−2,0,2) with multiplicity one each. Substitution gives

    J_d = −(d+3)(d²−d−4)/(2d),

which is nonzero for d≥5. The checker verifies this as a rational identity in d. Hence these d−3 shuffle columns are independent modulo all nested tests. On a mixture of nested responses and these columns, first read each m<d weight by J_m and subtract its column; then J_d recovers the last weight. This statement is about these specified columns, not uniqueness of arbitrary representations by graphs.

## What remains

Let B be the space with the allowed prefix constraints for bipartite critical responses (dimension h−2). The new readouts are onto Q^(d−3) on B. Its subspace where they all vanish has dimension **h−d+1**. It contains all nested responses. For the desired bipartite saturation it suffices and is necessary for the rest of the chosen bipartite tests, *after subtracting the explicit shuffle block*, to span this common kernel. It would be incorrect to discard all the other shuffles: direct finite calculations already show the nested family alone need not fill the common kernel. The two nonbipartite tests from the original gate are separate. The [face inverse](ramsey_four_stay_faces.md) shows that the remaining dimension deficit is at most linear in d, but does not prove it zero.
