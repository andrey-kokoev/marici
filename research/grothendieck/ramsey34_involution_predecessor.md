# R(3,4): derive the eight-state predecessor under the retained involution

## Question:

The nine antipodal pairings cannot give a legal eight-state predecessor while retaining the full residual quarter-turn. What happens if we retain its square instead?

## Answer:

The square has four fixed states and exchanges two pairs. Under this weaker symmetry, Ramsey legality determines one unlabelled graph shape: an eight-cycle with two opposite-vertex links. An explicit constructor on eight of the nine pairings follows from an omitted four-cycle and one additional marked pair partition.

This is an attaining construction for this particular Ramsey problem. The need for the additional mark is proved; its admission by the original BRNN relations remains open.

## 1. The retained symmetry

Let D be the nine derangements of four generator labels. Omit a four-cycle q. Conjugation by q on D minus {q} has orbit sizes 1,1,2,4 and cannot preserve a legal R(3,4) coloring, as proved in `nine_antipodal_pairings_and_ramsey34.md`.

Retain only h: sigma ↦ q² sigma q^(-2). Its orbits are:

- four fixed states: q^(-1), q², and the other two double transpositions x,y;
- P: the two square roots of x;
- Q: the two square roots of y.

It fixes the four states individually and exchanges each root pair. The two pairs P and Q are interchanged by the discarded quarter-turn. They are inverse-cycle pairs, not new unmarked participants.

## 2. Classification theorem

Let a red/blue complete graph on eight vertices have no red triangle and no blue four-clique. Suppose it admits an automorphism h with four fixed vertices F and two exchanged pairs P,Q.

Then, after exchanging the names P,Q if necessary:

1. the internal edge of P is red;
2. the internal edge of Q is blue;
3. P has no red links to F;
4. the red P–Q links form a perfect matching;
5. both Q vertices have the same two red neighbors N in F;
6. the red graph on F is a four-vertex path with endpoints N.

Conversely every such pattern is legal and h-invariant.

### Degree bounds used in the proof

Each vertex has red degree at most three: four red neighbors would be mutually blue and form a blue four-clique.

Each has red degree at least two: red degree at most one leaves at least six blue neighbors, and R(3,3)=6 gives either a red triangle or a blue triangle which joins the original vertex to form a blue four-clique.

For completeness, R(3,3)≤6 follows by looking at any vertex's five incident edges. At least three have one color. An edge of that color among those three closes a triangle with the vertex; otherwise those three form a triangle of the other color.

Thus 2 ≤ red degree ≤ 3 throughout.

### Exactly one exchanged pair has a red internal edge

A fixed vertex is red-adjacent to both members of an exchanged pair or to neither. If that pair has a red internal edge, it cannot have any red neighbor in F, because that would make a triangle.

If BOTH P and Q have red internal edges, neither connects red to F. At the degree lower bound each vertex needs a cross-link to the other pair. Symmetry permits zero, one matching, or all four cross-links. Zero fails the degree bound; all four make a red triangle. A matching leaves a blue cross-pair. Since F must contain a blue edge (otherwise it contains a red triangle), that blue cross-pair and the blue edge in F make a blue four-clique. Impossible.

If BOTH P and Q have blue internal edges, each pair must have at least two common red neighbors in F: otherwise at least three fixed vertices are blue to the whole pair, and avoiding a blue four-clique would require those three fixed vertices to form a red triangle.

The cross-links cannot all be blue, since P union Q would then be a blue four-clique. They cannot all be red, since each moved vertex would have at least two cross-neighbors and two fixed red neighbors, exceeding red degree three. Thus the cross-links must form one red matching. The degree bound then gives exactly two fixed red neighbors for each pair. These two sets must be disjoint: any common member would form a red triangle with a matching edge. But the two fixed neighbors of Q must be mutually blue, since Q is red-adjacent to both. They are blue to P, so they form a blue four-clique with P. Impossible.

Therefore exactly one internal edge is red. Call that pair P.

### The remaining links are forced up to retained matching choices

P has no fixed red neighbor. Its internal edge contributes degree one, so the P–Q links must be a red matching; all four would make a triangle. Each Q vertex then has one red cross-neighbor. Since Q is internally blue, the preceding blue-four-clique argument forces at least two fixed red neighbors. The degree upper bound permits at most two. Denote them by N, with |N|=2, and write K=F minus N.

The edge on N is blue, because both members are red neighbors of either Q vertex. The edge on K is red, because a blue edge on K would form a blue four-clique with Q.

Each n in N already has two red Q-neighbors, so it can have at most one fixed red neighbor. Each k in K has no red neighbor outside F and has only one red neighbor so far, its partner in K; it needs at least one red neighbor in N. Therefore the red N–K links are exactly a perfect matching. The fixed red graph is the path N–K–K–N.

This proves the classification without generating graphs.

## 3. Direct legality proof for the constructed pattern

Write the fixed path as f1–f2–f3–f4. Both Q vertices link red to f1 and f4. P has its internal red edge and one matching link to Q at each endpoint. All other links are blue.

There is no red triangle:

- the fixed path has none;
- Q's fixed neighbors f1,f4 are not red-adjacent;
- Q has no internal red edge;
- P has no fixed red neighbor;
- its matching to Q gives no common Q neighbor for the P edge.

A red-independent set has at most three vertices:

- It contains at most one P vertex.
- If it contains one P vertex and no Q vertex, it can take at most two vertices of the fixed path.
- If it contains one P vertex and a Q vertex, only the unmatched Q vertex is available. The only fixed vertices available are f2,f3, which are red-adjacent, so at most one can be added.
- If it contains no P vertex and two Q vertices, again only one of f2,f3 can be added.
- If it contains no P vertex and at most one Q vertex, the bound is at most three, and in fact at most two when exactly one Q vertex is used.

Thus no blue four-clique exists.

The graph has 10 red edges: three on the fixed path, four from Q to the path endpoints, one within P, and two matching P to Q. Its degree multiset is four twos and four threes. It need not be cubic: degree three is forced at NINE vertices, not at eight.

## 4. The actual closed circuit

Name the pairs P={p0,p1}, Q={t0,t1}, with matching p0–t0 and p1–t1. Then a red Hamiltonian circuit is

    p0–p1–t1–f1–f2–f3–f4–t0–p0.

The remaining red edges are t0–f1 and t1–f4. Each joins opposite vertices of this eight-cycle. This derives the familiar eight-cycle-plus-two-opposite-links form from the involution and the Ramsey constraints.

This red circuit is a different object from the earlier alternating A/M pairing circuit. The theorem connects them only through the retained permutation-state carrier; it does not identify their edges.

## 5. Source-relative constructor on the nine pairings

Input an omitted four-cycle q and choose one of the two double transpositions x different from q². Put

    u=q^(-1), v=q², y=q x q^(-1).

Then y is the other such double transposition. Retain:

    fixed red path: u–v–x–y;
    P = the two roots of x;
    Q = the two roots of y.

Give P its red internal edge. Connect both Q vertices in red to u and y. Match each r in P to q r q^(-1) in Q. All remaining pairs are blue.

Conjugation by q maps the root pair of x bijectively to that of y. Thus the P–Q alignment is derived from q; no independent root orientation or external matching is supplied. The graph has exactly the classified form, and its legality follows from section 3.

The rule is equivariant under simultaneous relabeling of the MARKED data (q,x). It retains the h involution. It does not retain the unmarked q rotation, which exchanges the two root pairs with different internal colors.

### Example

Choose q=(1234), x=(12)(34). Then

    u=(1432), v=(13)(24), y=(14)(23),
    P={(1324),(1423)},
    Q={(1243),(1342)}.

The fixed red path is

    (1432)–(13)(24)–(12)(34)–(14)(23).

The cross matching is

    (1324)–(1243),
    (1423)–(1342).

Together with the internal P edge and the four Q-to-{u,y} edges, this specifies every red edge on the eight retained configurations.

The choice of x is a binary choice among existing pair partitions. One can retain both branches instead of selecting one. However, the native source must still admit this mark and the stated coloring rule. Equivariance of the constructor does not prove that it is the uniquely required native rule.

## 6. Why this predecessor cannot admit the ninth

Any legal coloring on nine vertices would give every vertex at most three red neighbors and at most five blue neighbors, by the same local arguments used above. With eight neighbors total, every red degree would be exactly three. The red degree sum would then be 27, contradicting the fact that each red edge contributes two ends.

Therefore the omitted configuration cannot be reattached to this constructed eight-state graph by any red/blue assignment while retaining Ramsey legality. This excludes the next size without testing possible attachments.

Together, the constructor and this obstruction prove R(3,4)=9. They also locate a specific conditional bridge from the nine antipodal pairing states to an attaining eight-state predecessor, rather than equating the two counts of nine.

## 7. What is forced and what is supplied

Forced by the stated symmetry and Ramsey constraints:

- opposite internal colors on the two exchanged root pairs;
- a four-state red path on the fixed states;
- two endpoint incidences per Q vertex;
- a perfect P–Q matching;
- a legal eight-state graph, with no legal extension to nine.

Supplied to the explicit constructor:

- the choice of an omitted four-cycle q;
- the marked pair partition x;
- the specific source-relative path convention u–v–x–y and the conjugation matching rule.

The symmetry classification alone leaves labeled choices. For a fixed involution, there are two choices of which exchanged pair has the red internal edge, six choices of path endpoints among the four fixed vertices, two endpoint-to-interior matchings, and two P–Q matchings: 48 labeled patterns. This is a count from the proved template, not an enumeration. The marked constructor selects a particular pattern by an additional explicit rule.

## Verification scope

The graph classification, legality, and nine-vertex exclusion above are direct mathematical proofs, not a mechanized theorem. No graph generator, independence checker, SAT solver, or certificate search was run.

`node --test research/grothendieck/tests/nine-antipodal-pairings.test.cjs research/grothendieck/tests/ramsey-antipodal-layers.test.cjs` passed all nine tests. The added algebra test verifies the squared-conjugation orbits and the stated P–Q matching. A separate static HTML check verified the displayed matrix dimensions, symmetry, self-entries, and local links. These checks do not replace the mathematical proofs. Browser rendering was not tested.

Working page: `ramsey34-involution-predecessor.html`.

## Unanswered:

Which existing BRNN row or boundary relation supplies the pair-partition mark x and the path convention? If none does, the correct output is the retained family of allowed labeled patterns, not a claim of unconditional native uniqueness.
