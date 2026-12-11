# Unordered complement-stage counts for the five-hub control

In the [prefix construction](ramsey_two_missing_mask_prefix_symmetries.md), allow any subset U of the five complementary supports, not just the printed insertion order. Keep the old stage distinguished, but forget the order of the new labels. For a fixed parent with group H on the five distinguished hubs, two such extensions are isomorphic respecting the old stage iff their subsets U lie in the same H-orbit. Necessity follows by restriction to the old stage and distinctness of the supports; sufficiency follows because transport commutes with taking the complement on the outside side.

The orbit-count polynomials by number of installed supports are:

| H action on the five hubs | Polynomial |
|---|---|
| Trivial | (1+x)^5 |
| One transposition | (1+x+x²)(1+x)^3 |
| Two transpositions acting independently | (1+x+x²)^2(1+x) |
| One simultaneous double transposition | ((1+x)^5+(1+x²)^2(1+x))/2 |

For an independently swappable pair, only the number 0, 1 or 2 installed matters. In the last row use Burnside: a subset fixed by the nonidentity element includes both or neither of each exchanged pair. The eight parent types have the four actions with frequencies 1,3,3,1 respectively. Evaluating at x=1 gives 32+3·24+3·18+20=178 distinct stage-marked assemblies instead of 8·32=256 labeled subset choices. This is not a count of insertion histories or of distinct numerical Ramsey outputs. For labeled mass, weight each orbit by its size. For additional marks, take orbits of the full marked move or use the stabilizer of the fixed marks.
