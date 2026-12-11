# Shared-hub interaction in the six-hub mask trace

Fix six independent hubs, distinct two-hub omission masks F, and a fixed marked mask in F for a one-contact restoration. Write m=|F|, d_h for the mask degrees, and t_h=1 at the two marked hubs and 0 elsewhere. The child trace from the hub-blade sectors is a(F)=B(m)+Σ_h[(2−t_h)2^{d_h}−t_h d_h], with B(m)=3·2^{m−1}+2m+69. This is the variable-order form of the [three-missing-pair calculation](ramsey_three_missing_pair_diagonal.md).

**Lemma.** Subtract B to give R. For any two distinct unused masks e,f, the mixed forward difference R(F+e+f)−R(F+e)−R(F+f)+R(F) is zero when e,f are disjoint, and (2−t_h)2^{d_h} when they meet at hub h. Indeed, first differences commute, and a hub term can survive both differences only at a shared endpoint. The linear part vanishes and the second forward difference of 2^d equals 2^d. In the raw trace the mixed difference also contains 3·2^{m−1}, even for disjoint masks. This calculation concerns the trace formula for a fixed marked mask, not a statement that every child satisfies further Ramsey restrictions.

Equivalently, with D the sum of the two marked degrees, a(F)=3·2^{m−1}+6m+79−2D+Σ_h(2−t_h)Σ_{k=2}^{d_h} binom(d_h,k). The inner terms count k-element sets of installed masks sharing h. Thus subtracting the displayed baseline and linear terms leaves only shared-hub incidences.
