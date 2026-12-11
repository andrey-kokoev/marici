# Adjacent one-contact labels: a deletion bound at order 19

**Lemma.** Let a simple triangle-free graph on 19 labels have an independent set O of size 12, minimum degree at least three, and distinct open neighborhoods. Let adjacent labels x and y outside O each contact exactly one label in O. Let C be the other five labels (the hubs). Write i(G) for the number of independent sets, including the empty set. For every deletion D, put a = i(G) and b = i(G−D). Then a ≤ 9001. If D is contained in C, then b ≥ 8192; otherwise b ≤ 6953. The deletion need not be independent for these bounds.

**Named-label blade proof.** On the exterior algebra of the label space, let N_j be exterior multiplication by label j composed with contraction by its dual (contraction first). It is the diagonal occupancy projector on the subset blades. The commuting contact filters 1−N_i N_j, multiplied over all edges ij, give a projector K. Its trace is a. Inserting the factors 1−N_j for j in D gives trace b. These are multiplicity traces, not nonzero tests on [parameter blades](ramsey_parameter_blade_substitution.md).

Write p and q for the unique outside contacts of x and y. Triangle exclusion gives p ≠ q. On the four labels the filter is exactly (1−N_p N_x)(1−N_x N_y)(1−N_y N_q). After deleting C, its scalar, singleton and pair sectors have ranks 1, 4 and 3; higher sectors vanish. The ten other labels are free. The graded trace is (1+4t+3t²)(1+t)¹⁰. At t=1 this is 8192, proving the hub-only bound.

For the upper bound, drop all hub–hub contacts. Keep one hub contact for each of x,y and two for each of p,q; minimum degree guarantees these choices. Dropping a filter cannot decrease trace. The ten ordinary outside labels have distinct supports of size at least three on the five hubs. First use all ten hub triples as a reference. With k hubs available, its trace is

$$f(k)=\sum_{j=0}^k {k\choose j}2^{\binom{5-j}{3}},$$

where a binomial coefficient is zero if its lower index exceeds its upper index. Indeed a selected j-hub blade leaves exactly that many triples disjoint from it. Thus f(3)=1079, f(4)=1105, f(5)=1140. The empty four-label sector leaves five hubs, the two sectors selecting x or y alone leave four, and each of the other five surviving sectors contains p or q and leaves at most three. The reference trace is at most 1140+2·1105+5·1079=8745.

Replace the reference triples by the actual ten supports. Only singleton hub blades can increase the trace: two selected hubs leave at most one admissible support, already present in the reference; three or more leave none. One selected hub can leave five ordinary labels free instead of four. To attain five requires all five admissible types on the complementary four labels. At most two hubs can attain five: three such lists have pairwise intersection at most one and would require at least 3·5−3=12 distinct supports. Thus the increase across the eight sectors is at most 2(2⁵−2⁴)·8=256. This proves a ≤ 9001.

Deleting a label in O removes at least 2¹¹ outside-only blades. Deleting x removes at least 2¹¹ blades consisting of x and a subset of O other than p; the same argument holds for y and q. Hence b ≤ 9001−2048=6953 for every other deletion.

For recovery of the ordinary supports from hub traces, see the separate [bounded-grade inversion theorem and restoration lemma](ramsey_bounded_grade_trace_inversion.md).

**Corollary (relative to the fixed baseline).** No positive deletion pair from this branch is a hole in run19/b5. The needed baseline facts are: through a=14000 no hole has b<8031, and the first a with a hole at b≥8192 is 9014. The first cutoff is documented in the [six-cover study](ramsey_replacement_six13.md); the second is from the sorted run19/h5 hole list for this baseline, starting its b≥8192 range at (9014,8445). Baseline identity: [order-19 note with b5 digest](ramsey_replacement_alpha13_order19.md).

**What the algebra proves.** In a separate space with named pair slots (a,b), let Q_R be the diagonal projector on the lemma's two allowed regions (a≤9001 and either b≤6953 or b≥8192). Let Q_B project onto the fixed baseline holes. The two baseline facts give Q_B Q_R=0 by disjoint diagonal support. Since the lemma places every realized pair in R, the corollary follows. This is a blade-algebra deduction *with* baseline input. A baseline-independent coverage proof would need, for example, a constructive smaller or reducible witness for every realized pair. The local contact projector alone does not prove those witnesses exist or determine the contents of b5.
