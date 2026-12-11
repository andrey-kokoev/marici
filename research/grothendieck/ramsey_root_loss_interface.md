# Root loss as an exact cross-interface coefficient

Let r=R(l−1,k), s=R(l,k−1), d=r−1, h=s−1. Trial total shortfall j gives order n=1+d+h−j. Choose x+y=j with a=d−x, b=h−y nonnegative, and named sides A,B of these orders. Let A avoid (l−1,k), B avoid (l,k−1). The root contacts exactly A. This already handles every forbidden set using the root or contained in one side.

**Local conservation law before gluing.** At order n every vertex degree lies between d−j and d, by applying the two side bounds at that vertex. In particular, for j=0 the new graph must be d-regular without any regularity assumption. Row i of the cross matrix needs d−1−deg_A(i) contacts and column t needs d−deg_B(t). Therefore 2(e(B)−e(A))=d(h−d+1). Equivalently, normalize the two cores to their own contact conventions by using A and the complement of B. Then 2(e(A)+e(complement B))=d(d−1)+h(h−1)−dh. This form is invariant under swapping d,h together with the two normalized cores. The edge scalar is only the first gate; compatible margins need not permit a Ramsey join.

**Zero-loss coefficient.** Put a variable u_i on each row and v_t on each column and z_it=u_i v_t. List the potential mixed forbidden rectangles, not completed graphs. For every old clique U in A and V in B with both nonempty and |U|+|V|=l, forbid all cross contacts on U×V. For independent U,V with |U|+|V|=k forbid all cross noncontacts there. Call these two signed families E. For a subfamily J⊆E let P and N be the unions of cells required present and absent respectively by the events in J. If P∩N≠∅ give the summand zero. Otherwise the summand is

    (−1)^|J| · product_{it in P} z_it · product_{it outside P union N} (1+z_it).

Sum the summands to get Z. This is marked inclusion–exclusion with row/column degree variables. Expanding conceptually, a named cross matrix violating b>0 events gets weight (1−1)^b=0. Every valid one contributes its row/column monomial with weight one, so the final coefficients are nonnegative integers. At j=0 the coefficient at the required row and column sums counts precisely the legal joins of these sides. It can be taken on the displayed factored terms without expanding named cross matrices. A positive coefficient is necessary AND sufficient. By fixing a cross entry and restricting each term accordingly, the coefficient splits into two nonnegative counts; taking a positive branch at each step constructs an attaining join.

**Positive loss.** Use the very same polynomial, but sum its coefficients at row exponents from d−j−1−deg_A(i) to d−1−deg_A(i), and column exponents from d−j−deg_B(t) to d−deg_B(t), clipped to possible cross degrees. Empty ranges give zero. The least j with a positive mass for some split and admissible side pair is the exact loss; it gives R(l,k)=r+s−j. The coefficient, not a pair of marginal maxima, is the part of this statement which actually eliminates the cross assignment. It does NOT eliminate dependence on the internal side families. Smaller sides at positive loss are not assumed to be restrictions of extremal sides.

## Neighborhood lemma: a shared member forces a pair value

**Lemma (standard).** Give every unordered pair of distinct members exactly one of the marks α and β. Forbid triangles with all three links marked α. If distinct members A and B are both α-neighbors of L, then AB has mark β.

**Proof.** L, A, and B are distinct. Marking AB with α would complete the forbidden triangle. AB exists, and β is the only other mark.

**Use in a partial matrix.** Retain L as the witness for assigning β to the unfilled cell AB: every legal completion must agree. The rule fills an existing cell; it neither generates a member nor assumes that a path composite is a link. With more than two marks the same argument excludes α but need not force a unique mark.

## Witnessed exclusion lemma for a partial Ramsey matrix

**Lemma.** Let $M$ be a finite set of marks. Each unordered pair of distinct members is blank or has one fixed mark. For each $m\in M$, forbid a clique of size $t_m\ge 3$ with every link marked $m$. Filling a blank cell $AB$ with $m$ creates such a clique if and only if there is a set $W$ of $t_m-2$ members outside $\{A,B\}$ such that every link within $W$ and every link from $W$ to either endpoint already has mark $m$.

**Proof.** Any newly created forbidden clique must contain the changed link $AB$. Remove its two endpoints to obtain $W$. Conversely, on $W\cup\{A,B\}$ the only missing link is $AB$; assigning it $m$ completes the clique.

**Cell rule.** Exclude each witnessed mark at $AB$, retaining one witness set per exclusion. If one mark remains, every legal completion uses it. If none remain, the witnesses certify that no legal completion exists. A remaining mark passes only this immediate test; it need not extend to a legal matrix. When $t_m=3$, the witness is a single common neighbor. The two-mark neighborhood lemma above is the case where excluding that neighbor's mark forces the other mark.

## Forced core edge count for (3,k)

**Lemma (triangle-free specialization of the conservation law).** Write $s=R(3,k-1)$, $d=k-1$, and $n=s+d$. In any legal $(3,k)$ graph at order $n$, every vertex has red degree $d$. At every root the blue-neighbor core has $s-1$ vertices and exactly $nd/2-d^2$ red edges.

**Proof.** The red neighbors of a vertex are mutually blue, so there are at most $d$ of them. The blue neighbors avoid a red triangle and a blue $(k-1)$-set, so there are at most $s-1$ of them. The bounds sum to $n-1$, so both are attained at every vertex. Count $nd/2$ red edges in the whole graph. Removing the root and its red neighbors removes $d$ root edges and $d(d-1)$ edges from those neighbors to the core. There are no red edges between the removed neighbors. Subtraction gives the stated count.

**Parity control.** At $(3,4)$, $s=6$, $n=9$, $d=3$. The degree sum 27 is odd, so no such graph exists.

**Computational input, separate from the lemma.** The [27-member core audit](../voevodsky/results/ramsey_39_root_edge_budget.json) reports a minimum of 85 red edges across all 477,142 catalogued $(3,8)$ cores ([checker](../voevodsky/checkers/ramsey_39_root_edge_budget.py)).

**Corollary.** At $(3,9)$, $s=28$, $n=36$, $d=8$. The required 27-member core would have $144-64=80$ red edges. Catalogue completeness and the floor of 85 exclude order 36. The [35-member cyclic witness](../voevodsky/results/ramsey_39_glue_vs_circle.json) supplies attainment separately. Passing the edge-count test in another case would not prove that the required port contacts exist.

## Family interface count

**Lemma.** Fix disjoint label sets for the two sides and the root's contacts. On each side take a family of legal labeled carriers. Assume the side choices are independent before joining, and that membership excludes every forbidden set internal to a side or containing the root. Allow any consistent prescription of individual pair values in advance.

Index the mixed forbidden events by their label sets and type (clique or independent set). For a collection $J$ of events, impose the pair values required for every event in $J$ to occur, in addition to the prescribed values. Let $L(J)$ and $R(J)$ count the family members satisfying the requirements internal to each side. Let $C(J)$ count the admissible cross assignments: zero for conflicting cross requirements, and otherwise two to the power of the number of free cross pairs. Then the number of legal rooted joins on these labels is

$$N=\sum_J(-1)^{|J|}L(J)R(J)C(J).$$

**Proof.** For fixed $J$, the requirements split over three disjoint sets of pairs. Thus the product counts the joins in which all events in $J$ occur, whether or not others occur. A join with event set $E$ contributes $\sum_{J\subseteq E}(-1)^{|J|}$, which is one if $E$ is empty and zero otherwise. This also proves the formula with prescribed pair values. If the count is positive, the two counts obtained by fixing a free pair to contact or noncontact sum to it. Repeatedly retain a positive branch to recover a filling.

Both families answer the **same named event collection**; separate family totals do not suffice. With full predecessor families at each deficit split, the least total deficit with a positive count is the root loss defined above. With restricted families the conclusion applies only to those families. This identity does not show that the required counts admit a compact representation.

**Scope.** This factors an exact criterion and construction using side structure, not a new compact numerical formula. The edge equality is cheap; the signed rectangle union sum can be exponentially large. In the zero-loss case the equality can sometimes settle impossibility without any interface calculation, e.g. at (3,9), where it would require 80 edges in a 27-label (3,8) core, below the known smaller-layer floor 85. The exact coefficient covers existence as well as impossibility; its practical compression is open.
