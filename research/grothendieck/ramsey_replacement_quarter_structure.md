# Quarter density: classify the shapes without generating graphs

Let ρ(J)=i(J)/2^|J|. Drop isolated vertices. Since independent-set counts multiply, a graph of density 1/4 either has one connected quarter-density component, or two connected half-density components, both P4. Write P_r for an r-vertex path, C_r for a cycle and K2 for an edge. Consider the connected case. Choose a maximum-degree vertex v, D=deg(v), H=G-v and S=N(v). The degree split gives

    ρ(H-S) = 2^D (1/2 − ρ(H)).                        (1)

S is independent and any vertex of degree D in H is forbidden in S. Removing vertices never decreases density. The [gap lemma](ramsey_replacement_quarter_power.md) gives ρ(H)≤15/32, D≤5. In listing H we suppress its isolates: all must lie in S by connectivity. Thus once the marked nonisolated vertices in S are specified, fill its remaining places with fresh leaves of v. This convention is used throughout.

**Low degrees.** A connected graph of degree at most two is a path or cycle. Neither has density 1/4. The path count is F_{r+2}, the cycle count F_{r-1}+F_{r+1} (F_0=0,F_1=1). Their densities decrease with length: for both, a count at the next length is the sum of the preceding two and is less than twice the current count. The crossing is between P7 and P8, and between C6 and C7. An isolated vertex or a single edge also fails.

**D=5.** Equality is necessary on both sides of the bound 1/2 ≤ 15/32 + 1/32. The gap lemma forces H=P3+K2, and S must cover every edge. Mark the center or the two ends of P3, and one endpoint of K2. This gives two constructions.

**D=4.** Equation (1) requires 7/16 ≤ ρ(H) < 1/2. If H has a vertex u of degree d≥3, H-u has at least one edge (otherwise ρ(H)>1/2). Hence ρ(H)≤(3/4+2^-d)/2≤7/16. Equality forces d=3 and exactly one edge in H-u, met by N(u). Its nonisolated part is F, a claw with one arm subdivided. If H instead has degree at most two, the path and cycle densities and their products in this interval give only C4 and P3+K2. For example P5 and all longer paths have density below 7/16, two components other than two edges or P3+K2 give density below the interval, and even three edges give only 27/64. For F and C4 equation (1) requires S to be an independent vertex cover. In a connected bipartite graph this means an entire color class. Either class of F works; both classes of C4 are equivalent. For P3+K2 the required remaining density is 1/2, which no induced subgraph of P3+K2 has (there is no P4). This gives three constructions.

**D=3: sources for H.** Now 3/8 ≤ ρ(H) < 1/2. If H has degree at most two, the complete list, by multiplying path and cycle densities, is P5, C4, P3+K2, P4+K2, 2P3, 3K2. In particular P6 and C5 are already below the interval and four components give at most (3/4)^4. If H has a cubic vertex u, then (1) applied as a degree split in H gives ρ(H-u)≥2(3/8)−1/8=5/8. A triangle-free graph of density at least 5/8 is edgeless, K2 or P3, up to isolates: two disjoint edges already give at most 9/16, and a pairwise-intersecting edge set is a star, with three arms already too many. The edgeless case gives ρ(H)>1/2. Starting from K2 gives either a disjoint claw and an edge, or F. Starting from P3 requires equality (ρ(H)=3/8) and N(u) must cover the path, either by its center or both ends. This exhausts the possibilities for H.

**D=3: attach v.** The following conditions use (1). Labels on a path run from one endpoint to the other. A marked vertex is adjacent to v.

| H without isolates | Required ρ(H-S) | Allowed marks, up to symmetry |
|---|---:|---|
| P5 | 3/4 | Leave just one edge. Independent marks remove three edges in total, so mark one internal vertex and a nonadjacent end: {1,3} or {1,4}, up to reversal. |
| C4 | 1/2 | None: no induced P4. |
| P3+K2 | 1/4 | None: deletion cannot lower density. |
| P4+K2 | 1 | One color class of the path and one endpoint of the edge. |
| 2P3 | 7/8 | None: a graph with an edge has density at most 3/4. |
| 3K2 | 5/8 | None: the remainder is a matching. |
| claw + K2 | 5/8 | The claw center is forbidden. Leave a P3 and remove the separate edge: mark one leaf and one edge endpoint. Keeping the edge would require the remaining claw to have density 5/6. |
| F | 1/2 | Leave a P4: remove one short leaf. |
| u joined to the center of P3 and two fresh leaves | 1 | Impossible: u cannot be marked; all its neighbors would have to be marked, but the center already has degree three. |
| u joined to both ends of P3 and one fresh leaf | 1 | Mark all three neighbors of u. They cover every edge. This gives K3,3 minus one edge. |

Thus there are six degree-three constructions, three degree-four constructions and two degree-five constructions. Exhaustiveness follows from the density cases, not from generating trees or graphs.

**A bounded formula for deletion counts on these templates.** Take a vertex cover C (e.g. v and a color class of H). For W⊆C let m_W count the outside vertices with neighborhood W. For every independent T⊆C, let r_W be the number of retained outside vertices of type W. If W meets T then r_W=m_W; otherwise 0≤r_W≤m_W. The possible remaining counts are exactly the values

    b = sum over independent A⊆C−T of 2^(sum of r_W over W disjoint from A).

Here T is the deleted cover part, A the cover part of an independent set in the surviving graph. This is a fixed finite calculation independent of k. For two P4s simply multiply their remaining counts {3,4,5,6,8}. For a core of order n giving b=q·2^e with q odd, adding isolates permits b'=q·2^j exactly for j≥e and k−j≥n−2−e. Remove costs zero and one (odd parts 1,3,5 for k≥3); there are no quarter-density graphs at k<4. Take the union of these ranges. The [formula evaluator](ramsey_replacement_quarter_templates.py) uses only the explicit templates above; it reproduces every exponent bound of the [original table](ramsey_replacement_quarter_power.md) without generating candidate graphs. Finite arithmetic on the templates remains; it is not a claim that no case distinctions are needed.
