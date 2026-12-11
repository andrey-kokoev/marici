# The nine antipodal pairings: structure and the missing Ramsey bridge

## Question:

Is there a structural connection between the nine fixed-point-free pairings of four antipodal ports and R(3,4)=9?

## Answer:

The nine pairings split into three fibers of size three. Each fiber has one reciprocal-pair configuration and two mutually reversed four-cycles. This decomposition is canonical under relabeling of the four generators. It exposes an obstruction to assigning Ramsey colors from bare unmarked pairings alone.

No graph search, independence checker, solver, or certificate search is used below.

## 1. A canonical three-by-three organization

Let D be the fixed-point-free permutations of four labels. They are the possible second perfect matchings disjoint from the fixed antipodal matching. Let P be the three double transpositions:

    p1=(12)(34), p2=(13)(24), p3=(14)(23).

Define h:D→P by

    h(sigma)=sigma       if sigma has order two,
    h(sigma)=sigma²      if sigma has order four.

This definition uses no distinguished generator. It commutes with conjugation by every relabeling in S4. Each fiber has three elements:

| Fiber | Reciprocal-pair state | Four-cycle | Its reverse |
|---|---|---|---|
| p1 | (12)(34) | (1324) | (1423) |
| p2 | (13)(24) | (1234) | (1432) |
| p3 | (14)(23) | (1243) | (1342) |

Each four-cycle is a square root of the reciprocal-pair state in its fiber. Its inverse is the other square root. There is no preferred plus orientation in a fiber without further marks.

The partition types alone would give only two configurations up to arbitrary generator relabeling. Side exchange sends sigma to sigma^(-1); it fixes the three double transpositions and exchanges the six four-cycles in three pairs. Quotienting by this exchange gives six states, not nine. Requiring all-six middle coverage keeps the six four-cycles; quotienting those by reversal gives three.

Thus nine counts labeled retained states before either restriction or quotient.

## 2. The middle six read the same fibers differently

For a reciprocal-pair state p=(ij)(kl), the selected square boundaries omit exactly the middle pairs ij and kl.

For a four-cycle q, all six middle pairs occur. A pair {i,j} occurs in BOTH selected squares starting at i and j precisely when q(i)≠j and q(j)≠i. For a four-cycle these are exactly its two opposite pairs, namely the pairs exchanged by q².

Hence a fiber has a common pair partition:

- in its order-two state, the two pairs are absent;
- in its two order-four states, those same pairs have multiplicity two;
- the remaining middle pairs have multiplicity two in the order-two state and multiplicity one in the order-four states.

This is a stronger invariant than a count of covered cells. The middle occurrence records recover h(sigma), but cannot distinguish q from q^(-1) by multiplicity alone. Directed route records are needed for that distinction.

## 3. The nine are not nine independent parameters

The allowed matching positions form the bipartite graph K4,4 with an antipodal perfect matching removed. It is connected. Its twelve allowed entries satisfy four row-sum and four column-sum equations, with one redundant equation. The real doubly stochastic face therefore has affine dimension

    12 − (4+4−1) = 5.

It has an interior point relative to these equations: every allowed entry equals 1/3. Its permutation vertices are the nine derangements. Thus the configuration count is nine, while the continuous matching polytope has dimension five. Neither quantity is automatically a count of Ramsey vertices.

This polytope is an auxiliary description, not a proposed physical state space or an operation to run.

## 4. A canonical three-state subset obstructs an invariant binary coloring

Suppose a red/blue edge relation on D uses only the bare permutation data and is invariant under simultaneous relabeling:

    c(g sigma g^(-1), g tau g^(-1)) = c(sigma,tau).

The three order-two states P are permuted as the full symmetric group S3 by conjugation in S4. Therefore all three unordered pairs of distinct elements of P must receive the same color.

To avoid a red triangle, these three edges MUST be blue. Thus P is a canonical blue triangle in any such triangle-free coloring.

This does not itself give a blue four-clique: a fourth state would have to be blue-adjacent to all three. Further constraints determine whether that happens. The next argument gives a stronger obstruction.

## 5. A general eight-vertex symmetry obstruction

**Lemma.** A legal eight-vertex coloring for R(3,4) cannot have a color-preserving automorphism with cycle structure 1+1+2+4.

Proof. Call its two fixed vertices u,v, its two-cycle {x,y}, and its four-cycle C.

Every vertex has between two and three red neighbors. The upper bound is three, since four red neighbors would be a blue four-clique. The lower bound is two, since six blue neighbors would contain a red triangle or a blue triangle by R(3,3)=6; the latter joins the vertex to form a blue four-clique.

Since u is fixed, its red-neighbor set is a union of orbits of the automorphism. It cannot include C, since that would give four red neighbors. To reach red degree at least two, it must include both x and y. The same holds for v.

Therefore uv is blue: otherwise u,v,x would form a red triangle. Both u and v are blue-adjacent to all four vertices of C. If any pair of vertices in C has a blue edge, that pair together with u,v is a blue four-clique. Avoiding this would require every edge inside C to be red, which contains a red triangle. Contradiction.

This is a direct proof, not an enumeration of eight-vertex graphs.

## 6. Every one-state deletion of the bare nine has this obstruction

Conjugation by a four-cycle q acts on D as follows:

- q, q^(-1), and q² are fixed;
- the other two double transpositions are exchanged;
- the other four four-cycles form one four-cycle.

To justify the last item: the only derangements commuting with q² are q, q^(-1), and the three double transpositions. Thus no other four-cycle can have orbit one or two under conjugation by q, so its orbit has size four.

Now delete any one state d:

- If d has order four, choose q=d. Two of the three fixed states remain.
- If d has order two, choose a four-cycle q with q²=d. Again two fixed states remain.

In both cases conjugation by q preserves the deleted state and acts on the remaining eight with cycle structure 1+1+2+4. The lemma rules out any legal coloring invariant under this relabeling.

**Conclusion:** no rule depending only on the bare pairings and the identity of the omitted pairing, natural under generator relabeling, can produce an attaining eight-vertex coloring on the other eight states.

This is stronger than ruling out restrictions of a single fixed coloring on nine states. The coloring may depend on which state was omitted; it still fails if it retains all residual relabeling symmetry.

The theorem does not exclude an intrinsically marked carrier, a different predecessor operation, a non-equivariant choice, or a relation with more structure than one binary edge color. It identifies a particular symmetry which any successful eight-state construction on these states must break.

The original BRNN row and boundary marks might supply such a distinction INTERNALLY. They must not be discarded and then replaced by an external alignment. The bare pairing model used in this theorem does not include those marks.

## 7. Connection to the Ramsey nine

The exact nine pairings provide a small candidate configuration carrier with useful internal structure. They do not yet provide:

1. a native red/blue relation on pairs of configurations;
2. a legal eight-configuration predecessor;
3. a rule transporting its actual comparisons when a ninth configuration is admitted.

For R(3,4), the standard nine-vertex obstruction forces red degree three at every vertex, then contradicts the even sum of graph degrees. The nine pairing states have not been bound to those red-neighbor obligations. Equating the two nines would skip the main step.

## Verification

Run `node --test research/grothendieck/tests/nine-antipodal-pairings.test.cjs research/grothendieck/tests/ramsey-antipodal-layers.test.cjs`.

All eight tests passed: three algebra checks on the explicitly named nine permutations and five existing DOM-stub interface checks. The algebra checks verify the displayed square roots, middle multiplicities, and residual orbit structure. The coloring obstruction is the direct proof in section 5, not a graph search or a machine-checked theorem. Browser rendering was not tested.

Working explanation: `nine-antipodal-pairings.html`.

## Unanswered:

What source operation changes a retained state into an admissible neighbor, and which marks does that operation preserve? This must determine an actual binary relation or a precisely typed richer relation. The useful data already available are the fiber h(sigma), middle-pair multiplicities, and directed route orientation. They must not be collapsed to the number nine.
