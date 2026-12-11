# Switch-point seeds attain both path-core capacities

Fix a root, its d ≥ 2 independent neighbors (arms), and its nonneighbors inducing the path P_n on n vertices. Arm–path contacts are free to choose subject to triangle avoidance. Write K_d(n) for the least independence number of such a join.

## Lemma 1. Critical switch-point seed

At n = 2d−2 a join exists with independence number exactly d. Put m=d−1 and write the path in order L₁,R₁,…,Lₘ,Rₘ. For 0 ≤ i ≤ m, arm aᵢ contacts Lⱼ when j ≤ i and Rⱼ when j > i. It contacts one vertex per pair and never makes a right-to-left switch. Thus it contains neither end-pair Lⱼ,Rⱼ together nor the boundary pair Rⱼ,Lⱼ₊₁ together in its neighborhood. No triangle occurs.

Let T be an independent path set. If it contains Lⱼ and Rₖ with j<k, it blocks every arm: indices i≥j see Lⱼ and indices i<k see Rₖ. Since T takes at most one vertex per pair, it blocks at least |T| arms. Otherwise all selected right vertices precede all selected left vertices. Match each selected Rₖ to aₖ₋₁ and each selected Lⱼ to aⱼ. These are distinct incident arms, including when only one kind of vertex occurs. Thus in either case an independent set without the root takes at most |T|+(d−|T|)=d vertices. With the root it takes at most 1+m=d. The arms attain d.

## Lemma 2. Exact allowance at a fixed split

For all n ≥ 1, K_d(n) = max(d, 1+ceil(n/2)). The arms and the root with alternate path vertices give the lower bounds. For a shorter path delete endpoints of the critical seed; all d arms remain. For a longer path append a tail of t=n−(2d−2) vertices and give them no arm contacts. Any independent set contains at most d seed vertices and ceil(t/2) tail vertices. Their sum is 1+ceil(n/2), so the lower bound is attained. This solves the unrestricted path-core recurrence of THR-08; prescribed contacts are not covered.

## Lemma 3. Induced nesting

The critical seed at allowance K+1 contains the preceding critical seed as an induced rooted subgraph for K ≥ 2. Append the next path pair L_K,R_K and attach each old arm to R_K. Give the new arm contact with the root and all left endpoints through L_K. These are precisely the switch rows for the new seed. No old edge changes. Delete the new arm and last path pair to reverse this specified growth step.

## Corollary. Exact family boundary

At allowance K ≥ 2, the two lower bounds of Lemma 2 require d ≤ K and n ≤ 2K−2. Hence order 1+d+n is at most 3K−1. Lemma 1 with d=K attains both capacities on one assignment. Thus 3K−1 is the exact maximum order in this family. It gives the unrestricted lower bound M_K ≥ 3K−1, but excludes order 3K only for the path-core family. No numerical improvement over known Ramsey bounds is asserted.
