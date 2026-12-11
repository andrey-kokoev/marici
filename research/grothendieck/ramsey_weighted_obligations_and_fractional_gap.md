# Weighted obligations: a valid inequality and two completeness failures

Parents: ROUTE-EXTREMAL, EXTREMAL-13–16 and 31. This batch tests an explicit inequality, not whether a histogram reconstructs a graph. All arguments below are symbolic; no search, optimizer, or graph checker was run.

## Fixed-support formulation

Fix a root v of degree K, its independent neighborhood A, and core vertices X. Each x∈X has a nonempty full support S_x⊆A. Assume the installed root/support edges meet the neighbor degree budgets. An edge xy inside the core is available exactly when S_x∩S_y is empty. Let D be this availability graph and c_x=K−|S_x| the remaining core-degree capacity.

Required groups comprise (i) all inclusion-minimal groups F with |⋃_{x∈F}S_x|<|F|, and (ii) all K-element core subsets. Every required group must contain an installed core edge. Together with triangle avoidance this is exact: an independent core set violates the support-union inequality only if it contains a minimal deficient group, while a core independent K-set would join v. The minimal deficient groups are circuits of the support transversal matroid.

## EXTREMAL-32 — Weighted obligations give a valid degree-and-triangle inequality (proved)

Give required groups nonnegative weights w_F. For an available edge e=xy put L_e=Σ_{F⊇e}w_F. Choose nonnegative vertex prices p_x and prices q_T on triangles of D such that

    L_xy ≤ p_x+p_y+Σ_{T containing xy}q_T

for every available edge. Every legal completion then satisfies

    Σ_F w_F ≤ Σ_x p_x c_x + 2Σ_T q_T.

Proof: each required group contains at least one installed edge, so its weight is counted at least once in the weighted sum over installed edges. Apply the coefficient bound, then deg_H(x)≤c_x and at most two installed edges per triangle of D. No balanced cover hypothesis is used. Setting all triangle prices to zero gives the degree-only form.

This supplies an exclusion certificate when its left side exceeds its right side. It does not claim a uniform source-independent choice of prices or completeness for integral completion.

## EXTREMAL-33 — Degree-only prices detect every impossible support assignment (refuted)

Take K=5, A={1,2,3,4,5}, and six core vertices s₁,s₂,s₃,p₁₂,p₁₃,p₂₃. Give s_i support {i} and p_ij support {i,j}. There are 12 vertices including the root. Each required triple {s_i,s_j,p_ij} has only one available internal edge, s_i s_j. All three singleton edges are therefore required, forming a triangle. No triangle-free completion exists.

Nevertheless the degree/group relaxation is feasible. Install the triangle on s₁,s₂,s₃ and the three edges s_i p_jk where {i,j,k}={1,2,3}. The singleton core degrees are three (capacity four) and the pair-state degrees are one (capacity three). The root-neighbor degree budgets also pass. Every independent core group satisfies Hall: a pair-only group has at most three vertices and enough union labels; a group containing s_i contains no other singleton or opposite pair and can contain only p_ij,p_ik. Such a group has at least as many union labels as vertices. The core independence number is three, so all five-vertex group obligations pass as well. Only triangle avoidance fails. This feasible relaxation prevents any degree-only weighted inequality from separating the assignment.

Triangle prices expose the failure immediately. Weight the three required triples by one. Price the triangle on the singleton vertices by one, with all vertex prices zero. The coefficient condition holds, but the proposed completion would require 3≤2. Thus EXTREMAL-32 detects this obstruction.

## EXTREMAL-34 — Degree-and-triangle prices detect every impossible support assignment (refuted by an explicit fractional assignment)

Take K=7 and seven independent arms. Use one core vertex for every two-subset of the arm labels except {1,2}. There are 20 core vertices and total order 28. All supports are distinct pairs. The availability graph is KG(7,2) with the vertex {1,2} removed: two core vertices are adjacent exactly when their pair labels are disjoint.

Give every available edge fractional value 1/2, except the edge joining {3,4} and {5,6}, which receives value one. This is not a graph; it is a fractional assignment used to test the inequality's scope.

It satisfies all of the following:

- Edge values lie in [0,1].
- Each available triangle has sum at most two: at most one of its edges has weight one, and the others have weight 1/2.
- Each core-degree capacity is five. Before the exceptional increase, vertices disjoint from {1,2} have weighted degree 9/2, and those meeting it have weighted degree five. The two increased endpoints were both in the first class and now have degree five.
- Arm degrees are six at labels 1,2 and seven at the other labels. The root degree is seven. Total core vertex degrees, after adding their two support contacts, are 6.5 or seven. Thus even the predecessor-derived degree floor five passes fractionally, using M_6=22.
- The total edge weight of the whole assignment is the integer 95: seven root edges, forty support contacts, and forty-eight core edges. A total-edge parity test does not reject it.
- Every required group receives internal edge weight at least one, as proved next.

### All group inequalities pass, not just small ones

A family of distinct two-subsets with no disjoint pair is a star or a triangle. It is Hall-independent and has at most six members on seven labels. If a family has exactly one disjoint pair, say ab and cd, every additional member must join one of {a,b} to one of {c,d}. At most two such cross pairs can be used without creating another disjoint pair. Thus the family has at most four members, on four labels, and is again Hall-independent (as are its subfamilies).

Consequently every deficient group, and every seven-element group, contains at least two available edges. Each has weight at least 1/2, so every required-group inequality holds. Increasing one edge cannot spoil these lower bounds.

### Why this refutes completeness

An integral triangle-free completion satisfying all required groups would have α≤7 on 28 vertices. The known threshold M_7=27 excludes it. This existing Ramsey threshold is an explicit input to the counterexample, not a new proof of that threshold.

The fractional assignment satisfies every inequality used in EXTREMAL-32, including all required groups. Hence no nonnegative combination of these group, degree, and triangle inequalities can exclude this assignment. Even adding the elementary edge bounds and the stated degree floor does not help: the same fractional point passes them. The obstruction requires an additional valid inequality or integrality argument, not merely better prices within this system.

## Understanding change

The degree-and-triangle inequality is valid and stronger than degree capacity alone. It detects a concrete forced-triangle obstruction. But it is incomplete even with every deficient group and every K-subset present: the order-28 pair-state assignment has a fractional solution and no integral completion. Thus the next missing factor is joint integrality/global consistency, not another omitted small group in this example. This does not refute stronger moment or integral circuit inequalities.
