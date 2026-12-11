# Graded orbit projector for support assemblies

Let a finite group G permute m candidate supports. Over the reals, take the diagonal space with one rank-one projector p_J onto the coordinate blade for each installed subset J. Conjugating by the permutation outermorphism sends p_J to p_{gJ}, irrespective of the orientation sign on the blade. The averaging projector P onto invariants preserves installation grade |J|. Its rank on grade k equals the number of orbits of k-element subsets: the orbit sums are an invariant basis.

If c_j(g) counts the j-cycles in the support action of g, the graded rank polynomial is

$$F_G(x)=\sum_k \operatorname{Tr}(P|_k)x^k=\frac{1}{|G|}\sum_{g\in G}\prod_{j\ge1}(1+x^j)^{c_j(g)}.$$

Indeed the trace of g on a grade counts its fixed subset projectors in that grade. Each fixed subset is a union of cycles. This is the subset cycle-index formula (graded Burnside counting), written on blade projectors; it is not the signed trace on exterior vectors.

For r disjoint exchanged pairs and f fixed supports, independent pair swaps give (1+x+x²)^r(1+x)^f. A single simultaneous swap gives (1+x)^f [(1+x)^{2r}+(1+x²)^r]/2. For r=2 the difference is x²(1+x)^f. Setting f=1 adds one invariant each in grades two and three of the [five-support table](ramsey_complement_support_orbit_counts.md).

If only certain installed subsets are admissible, let Q be the diagonal filter on this projector space that retains those basis projectors. When admissibility is G-invariant, Q commutes with P and the legal orbit count in grade k is Tr(QP|_k). In general the unconstrained cycle product does not give this filtered count. If there are fixed marks, use their stabilizer, or transport the marks as part of the object. Orbits count unordered assemblies, not histories or distinct numerical outputs.
