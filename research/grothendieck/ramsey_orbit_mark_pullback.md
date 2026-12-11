# A permutation-indexed module for the two graded arrows

At object (n,a), use observables indexed by triangle-free graph patterns H on n vertices up to permutation (include isolated vertices). On a parent G let t_H(G) be the fraction of bijections from H's labels to G's labels that carry every required edge to a positive edge. Thus t_empty = 1; no condition is placed on the other pairs. Extend evaluations linearly to weighted populations. This family is deliberately not defined by tests at later depths.

## Closed action on the indices

Fix a child pattern H on n+1 slots. For each possible slot v of the new vertex, identify the remaining slots arbitrarily with [n]. Let P be the required old edges and R the required old neighbors of v. Sum over all old support sets S containing R. Write K(X) for the pairs inside X. A support is legal only when K(S) is negative. Define

$$L(P,D)=\begin{cases}0 & P\cap D\ne\varnothing,\\ \sum_{T\subseteq D}(-1)^{|T|}t_{[P\cup T]} & \text{otherwise}.\end{cases}$$

Brackets mean take the permutation class of the pattern on n slots. Drop triangle-containing terms since they vanish on the domain. For a fixed v and S put

$$A=L(P,K(S)),\qquad B=\sum_{J\subseteq\binom{[n]\setminus S}{a}}(-1)^{|J|}\,L\left(P,K(S)\cup\bigcup_{X\in J}K(X)\right).$$

The two pullbacks are

$$ S^* t_H=\frac{1}{n+1}\sum_v\sum_{S\supseteq R}B,\qquad I^*t_H=\frac{1}{n+1}\sum_v\sum_{S\supseteq R}(A-B).$$

Here S in a subscript or summand denotes a support, not the stay map. All summation sets, signs and coefficients are specified by the grade, the label count, and the output pattern. Equal output patterns have their coefficients added. The v sum may equally use one representative per vertex orbit of H with its orbit size.

**Proof.** Condition on which slot of a uniformly placed mark is new (weight 1/(n+1)). The placement of its remaining slots is uniform, so averaging any forced-positive pattern gives t of its permutation class. For fixed support S the triangle test is precisely that K(S) be negative. The grade stays at a exactly when no independent old a-set is disjoint from S. Inclusion–exclusion on those candidate a-sets gives B. The legal remainder gives an increase. Finally expand each negative-edge test as one minus its positive-edge indicator; this is L. These tests apply to each individual parent, hence to every population, whether or not its construction history was exchangeable.

**Composition.** Extend each arrow linearly to sums of pattern observables. Apply the pullbacks in reverse path order, starting at t_empty for a graded path count, or any t_H for a marked readout. Dually, the coefficient matrices update the vector of pattern moments forward. The proof identifies these with the pullbacks of the exact graph dynamics; relations between observables on a grade slice are respected on evaluation. This is a closed presentation, not a claim that the patterns are linearly independent on that slice or that their number is small.

**Example.** On the three-label grade-two slice, write E for the one-edge pattern and W for the two-edge path (pad E with an isolated vertex). The stay count is 4 − 3t_E + 3t_W and the increase count is 4 − 3t_E. On a one-edge parent these are 3 and 3. On a two-edge path they are 3 and 2. No parent or child catalogue enters the coefficient formulas.

[Exact-rational calculator and independent checks](ramsey_orbit_mark_pullback.py).
