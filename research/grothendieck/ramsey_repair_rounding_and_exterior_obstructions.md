# GA-MATCH next batch: rounding, demand compression, and exterior growth

Family: GA-MATCH. Parent results: GA-MATCH-23–33 and GA-DUAL-01–08. All slot-repair quantities below concern independent-support slots on a fixed named core. They are not fixed-K graph extensions unless explicitly stated.

## GA-MATCH-34 — For bipartite cores, integer repair cost is the ceiling of its fractional relaxation (open)

Claim: τ=ceil(τ_LP) for every bipartite core and processed slot state. The LP is the Hall-demand covering program in GA-DUAL-08. C₆ has τ_LP=18/5 and τ=4, so it does not refute this claim.

**Further exact control:** let H be n disjoint edges, n≥1, and start with n−1 universal slots. Only the independent n-sets have positive demand, each of one. There are Q=2^n such transversals. A maximal legal support is another transversal; it meets every demanded transversal except its unique complementary one. Every smaller support can be enlarged, so cannot improve the fractional optimum. Summing all Q constraints gives (Q−1)τ_LP≥Q. Assigning weight 1/(Q−1) to each maximal support attains equality. Thus τ_LP=Q/(Q−1). No one independent support meets all transversals, while the two shores do. Hence τ=2=ceil(τ_LP). These examples have unrounded gap approaching one, but zero rounding gap. Universal slots are explicitly allowed in the processed state.

## GA-MATCH-35 — The excess over the fractional ceiling is uniformly bounded on bipartite cores (open)

Claim: there is an absolute constant c with τ−ceil(τ_LP)≤c for all instances in GA-MATCH-34. GA-MATCH-34 implies this with c=0; its failure would not automatically refute this weaker claim. What follows now is only an instance-dependent bound: τ_LP≥Δ and τ≤2Δ, so 0≤τ−ceil(τ_LP)≤Δ. The first inequality follows from integer feasibility; τ_LP≥δ(T) follows by selecting a Hall-deficient subset of T. The disjoint-edge controls above do not produce a positive rounding gap. No uniform constant or unbounded-gap family is established.

## GA-MATCH-36 — A uniformly bounded number of Hall demands determines the integer repair optimum (refuted)

Claim: there is an absolute b such that every instance has at most b independent-set demands whose integer covering optimum equals the full optimum τ.

Use the disjoint-edge instance from GA-MATCH-34 with n≥b. Its full optimum is two. Given any at most b positive demands T₁,…,T_b, choose a different matching edge for each demand and select its endpoint belonging to that demand. The selected vertices lie on distinct edges, so form one independent support meeting every chosen demand. All other (smaller-set) demands have nonpositive right-hand sides and impose no additional requirement. Thus every subcollection of at most b demands has optimum at most one, whereas the full optimum is two. This refutes the claim even on bipartite cores. It does not refute a short structural proof using all demands, or GA-MATCH-33's different induced-vertex-witness assertion.

## GA-MATCH-37 — Slot-resolved component matching records determine the full matching state (proved)

Claim: on a disconnected core, retain for each component and each independent subset T_i which named slot subsets I_i permit a matching covering T_i. These records determine whether any independent union T=⋃T_i is matchable.

Proof: a global matching restricts to component matchings with pairwise disjoint used slots. Conversely select pairwise disjoint slot subsets supporting the component matchings and unite those matchings. Thus global feasibility is equivalent to the existence of disjoint allocations in the retained records. Original accepting incidences are not needed for this operation. The record may be large; this is not a compactness theorem. This repairs the false componentwise rule GA-MATCH-28 by retaining resource identity.

## GA-MATCH-38 — Bounded-size independent exterior groups suffice for full exterior legality (refuted)

Claim: there is an absolute b such that, for every bipartite matched base of order 2K and every triangle-safe exterior assignment, the inequalities |J|+α(H_J)≤K for independent exterior groups |J|≤b imply all such inequalities.

For any K≥3 take base H=K_(K,K) minus its diagonal matching, with shores {l_i} and {r_i}. It has a perfect matching (cyclic shift) and independence number K. Add K−1 mutually independent exterior vertices z_i, each supported on the nonedge {l_i,r_i}, for i=1,…,K−1. Triangle avoidance holds.

For a group J of j such vertices, the residual is the crown on K−j indices. If j≤K−2 its independence number is K−j: a crown with t≥2 indices has independence t by its perfect matching and independent shore. Thus |J|+α(H_J)=K. But the whole exterior J has j=K−1 and leaves the two nonadjacent vertices l_K,r_K. Its load is K+1. Every proper exterior group passes, yet the whole exterior fails. Choosing K−1>b refutes every constant b. This is a collective independent-set obstruction in the exact matched-base formulation, not only a slot analogy. A theorem bounding the needed group size as a function of K is a different claim.

## GA-MATCH-39 — Full named residual vertex sets and ranks preserve named exterior continuations (proved, but noncompressive)

Claim: fix the named base H and exterior graph. Two assignments with identical residual vertex sets V(H_J) and matching ranks for every independent exterior J permit identical later named exterior additions (the added vertices' base contacts and exterior contacts are prescribed identically).

Proof: every singleton {z} is independent, and V(H_{z})=V(H)\N_H(z). Therefore equality of the named singleton residual sets recovers every old exterior-to-base contact. Together with the fixed base and exterior graph, the two original graphs are identical. Every specified continuation is consequently identical as well. The matching ranks are unnecessary for this conclusion. The claim is true because its recorded sets retain all incidences, not because residual ranks have been shown closed under further deletion.

## Collective outcome

Demand-subcollection compression (36) and bounded exterior interaction depth (38) fail on explicit infinite families. Slot-resolved composition (37) is exact but may be large. The proposed full residual state (39) is exact because it reconstructs the assignment. Rounding claims 34 and 35 remain open after the controls above. No solver, optimizer, or numerical search was used.
