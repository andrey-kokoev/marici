# Mixed singleton/pair frames: forced matching and a capacity obstruction

Parents: EXTREMAL-36–37, LEM-COMP, ROUTE-EXTREMAL and ROUTE-GROWTH. This tests what replaces the complete-pair Hall construction when singleton states are present. The arguments are symbolic; no graph checker, optimizer, or catalogue search was run. Known input for the order-13 classification and order-14 exclusion: M_3=8. No priority claim is made for the classical Ramsey value or graph.

## LEM-MIX-01 — Every legal order-13 graph at K=4 has a forced singleton/pair frame

Let G be triangle-free on 13 vertices with α≤4. Neighborhood independence gives degree at most four; M_3=8 gives degree at least 13−1−8=4. Hence G is four-regular.

Fix any root v. Its four arms A are independent, and its core H has eight vertices. All core supports are nonempty. The arms each have three core contacts, giving total support incidence 12. If a_j counts support size j, then

    a_1+a_2+a_3+a_4=8,
    a_1+2a_2+3a_3+4a_4=12,
    a_1−a_3−2a_4=4.

There is at most one singleton-supported vertex per arm: two copies would be independent and replace one arm by two. Thus a_1≤4, forcing a_1=4,a_2=4,a_3=a_4=0. Each arm i has a unique singleton core vertex s_i.

Pair supports are distinct. Two vertices of type {i,j}, together with s_i, would be three independent vertices supported on two labels. Each pair support {i,j} also forces the edge s_i s_j, by applying the same three-on-two test to s_i,s_j and its pair vertex.

Let F be the graph on arm labels whose edges are the four pair supports. The degree-four condition at arm i gives 1(root)+1(singleton)+deg_F(i)=4, so F is a simple two-regular graph on four vertices: a four-cycle. The singleton vertices contain that cycle, and no diagonal may be added because it would form a triangle.

## CONSTR-MIX-01 — The remaining choices are exactly two perfect matchings

Index the four arms a_i cyclically modulo four. Let s_i have support {a_i} and p_i have support {a_i,a_(i+1)}.

The singleton graph is the cycle s_i s_(i+1). Among pair vertices, the only available edges are p_i p_(i+2), the two complementary edges. They are compulsory in a legal four-regular graph: a missing complementary edge could be added without a triangle, contradicting the degree-four ceiling.

Each singleton now has three installed incident edges (one arm contact and two singleton edges), so needs exactly one more. Each pair vertex also has three (two arm contacts and one complementary edge), so needs exactly one more. The remaining edge must run between singleton and pair vertices. Its allowed positions are

    s_i—p_(i+1) or s_i—p_(i+2).

These positions form an eight-cycle. There are exactly two perfect matchings, the two alternating choices. Reflection exchanges them, so they give the same unlabelled rooted graph.

### Legality of the constructed graph

All core edges join disjoint supports. The singleton cycle and pair matching are triangle-free; the cross edges form a matching, so cannot complete a triangle with a singleton edge. A triangle involving a pair complementary edge is excluded by LEM-COMP-01. Thus the full graph is triangle-free.

The core has independence at most three. An independent four-set would need two opposite singleton vertices and two pair vertices, since each of those two parts has independence at most two. The selected opposite singleton vertices have cross-matching partners that are an opposite pair of p-vertices. Avoiding those partners leaves the other opposite pair, which is an edge. Contradiction.

Every independent core group Y has |Y|≤3. It has at least |Y| support labels: a two-vertex group cannot be confined to one label, and a three-vertex group confined to two labels would have to be s_i,s_j,p_ij, which contains the forced singleton edge. Thus Y can join at most 4−|Y| arms. Sets containing the root have size at most 1+3=4. The arm set attains four. Hence α=4.

The construction has 13 vertices and 26 edges. Rotation i→i+1 acts on the arms, singletons, and pairs, fixing the root. This cyclic action emerges from the forced frame; it was not assumed to choose the graph.

### From the pentagon seed to the frame, with old identities retained

Choose a pentagon vertex c and add its leaf ℓ. Read the path opposite c as u–v–w–z. This is a reading order, not a deletion or renumbering. Add vertices t,X,Y and edges tX,tY,Xu,Xw,Xℓ,Yv,Yz. All unspecified new links are second-class. Reversing the path reflects the construction.

Use X as the frame root. In cyclic order its arms are (w,u,ℓ,t). The old singletons are s_0=z and s_3=Y; the old pair vertices are p_0=v and p_1=c. Add s_1,s_2,p_2,p_3 by CONSTR-MIX-01, with matching s_i—p_(i+1). This preserves, in particular, zc and Yv. The roles name the same vertices; no conversion to residue labels is required.

### Direct handoff from this frame to [3,6]

For each arm a, add a vertex b(a). Link the new vertices in the arm-label cycle F (not by adjacency between the arms themselves). Give b(a) three old contacts: a, the pair vertex matched to the singleton of a, and the singleton of the arm opposite a in F. All other new links are second-class. Equivalently, in the convention above the contacts are a_i,p_(i+1),s_(i+2).

Each triple is independent by the frame incidences, and the four triples are disjoint. Thus there is no new triangle. An independent six would require two opposite new vertices and four old vertices. For b(a_0),b(a_2), the available old vertices partition into the five-cycle X–a_1–s_1–p_2–a_3–X and the edge p_0–s_3. They supply at most three independent vertices. Rotation gives the other opposite pair. This proves legality at order 17 without changing an old link.

### Threshold calibration from the predecessor

At order 14 and allowance four, the degree floor from M_3=8 is five, contradicting the neighborhood ceiling four. Thus this frame construction and the predecessor exclusion recover M_4=13. This is a derivation of the known threshold, not a new Ramsey value. The classification above shows that any legal graph at order 13 has the forced frame and one of its two isomorphic matchings.

## LEM-MIX-02 — A spanning complete-bipartite pair frame cannot grow past four arms

Fix a degree-K root. Suppose every arm has its singleton vertex s_i, and the pair-support graph contains a complete bipartite graph on all arm labels, with parts L,R of sizes p,q≥2 and p+q=K. Larger core supports, if present, do not weaken the argument.

The singleton graph contains K_(p,q). It has no edges within either part, because any such edge would form a triangle. A singleton s_i with i∈L already uses q singleton edges and one arm contact, so at most K−1−q=p−1 further edges are available at s_i. Total further capacity on the p left singletons is at most p(p−1).

For each j∈R and each pair i,i'∈L, consider

    {s_i,s_i',p_ij,p_i'j}.

These four vertices are supported on three arm labels, so cannot all be independent. The only available internal edges are s_i p_i'j and s_i' p_ij. At least one is compulsory. The obligations for different j and unordered {i,i'} use different candidate edges, so they demand at least q binomial(p,2) further edges from left singleton vertices.

Therefore q binomial(p,2)≤p(p−1), giving q≤2. The symmetric argument gives p≤2. With p,q≥2, only p=q=2 remains.

This is a concrete Hall-type capacity obstruction: obligations indexed by one side and a pair on the other side compete for the same singleton degree budgets. It does not rely on the known Ramsey threshold.

## COR-MIX-01 — A strict pair-count bound when every arm has a singleton

At a degree-K root, K≥5, with a singleton vertex at every arm, pair supports cannot repeat and their support graph F is triangle-free. Mantel's bound gives a_2≤floor(K²/4). Equality would make F a spanning complete bipartite graph with both parts at least two, excluded by LEM-MIX-02. Hence

    a_2 ≤ floor(K²/4)−1.

If D_A=Σ_{a∈A}(K−deg a), the incidence budget with a_1=K is

    2a_2 + Σ_{s≥3}s a_s = K(K−2)−D_A.

Consequently

    D_A + Σ_{s≥3}s a_s
      ≥ K(K−2)−2 floor(K²/4)+2.

This is a necessary tradeoff between degree deficit and larger supports, not a complete mixed-frame criterion.

At K=5, a core consisting of five singleton states and six pair states would have order 17. It violates the strict bound a_2≤5. Thus the order-13 singleton/pair mechanism cannot reach order 17 merely by adding more pair states and allowing degree deficits. At a degree-five root of an order-17 legal graph, if all five singleton states are present, at least one core support must have size at least three. Alternatively some arm has no singleton state.

## What this adds

A mixed frame can still reduce to a matching problem, but the matching is between singleton and pair states after forced edges consume their budgets. At the first equality case this constructs and classifies the order-13 graph from predecessor constraints. Its attempted spanning complete-bipartite enlargement fails by a three-label demand versus degree-capacity inequality. The surviving extension problem must admit incomplete singleton coverage or larger support types and then analyze their new obligations; neither a universal constructor nor a new unrestricted threshold beyond this calibration is claimed.
