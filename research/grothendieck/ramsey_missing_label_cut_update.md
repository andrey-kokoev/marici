# Missing-label cuts: proved lemmas and an exact update operator

Parents: ROUTE-GROWTH, ROUTE-EXTREMAL, EXTREMAL-37, and the [complementary-support lemmas](ramsey_complementary_support_closure.md). These are conditional transition and accounting results, not an attaining construction or a sufficiency claim for cut counts. No checker, optimizer, or new graph search was run.

## State and notation

Fix root v, arms A=N(v), and core H=G−N[v]. Keep the named core vertices, full supports S_x⊆A, and installed core edges. Put B_x=A\S_x. For an edge e=xy put R_e=A\(S_x∪S_y)=B_x∩B_y. Triangle-free wiring requires disjoint endpoint supports on every core edge. Complementary edges have R_e=∅.

For omitted arm labels D⊆A, define F_D=H[{x:D⊆B_x}]. Thus F_D contains exactly the core vertices avoiding all labels of D. A legal graph at allowance K satisfies α(F_D)≤K−|D|. At D=∅, retain the stronger root-containing condition α(H)≤K−1. Write λ_D=K−|D| for D≠∅, and λ_∅=K−1.

## LEM-MASK-01 — Missing labels locate eligible common neighbors

For both proposed edges xz and yz to satisfy support-disjointness, the support of z must satisfy S_z⊆R_xy. Indeed S_z must avoid both endpoint supports. This is a necessary eligibility condition, not a claim that both edges can be installed: installing them together with xy forms a triangle. If all supports are nonempty and R_xy=∅, no such z exists, recovering complementary-edge safety.

## LEM-MASK-02 — Missing sets have a monotone one-arm transition

Retain the old graph as an induced subgraph and add exactly one new neighbor a of the retained root. Let T⊆V(H) be the old core vertices contacted by a. It must be independent in H, since two adjacent contacts would make a triangle with a. The new arm has no contacts to old arms.

For an old vertex x, B'_x=B_x if x∈T, and B'_x=B_x∪{a} otherwise. For an old edge xy, at most one endpoint belongs to T. Its missing set is unchanged if one endpoint belongs to T, and gains a if neither does. Old missing labels never disappear under this operation. This statement does not apply to arbitrary root changes, deletions, or edge rewrites.

## LEM-MASK-03 — Omitted-cut incidence gives exact binomial weights

A vertex x occurs in F_D iff D⊆B_x. An edge e occurs iff D⊆R_e. Therefore it occurs in binomial(|R_e|,t) cuts omitting t labels. For arm count d and disjoint support sizes s,t, this is the same binomial weighting as the retained-label hierarchy: an edge has d−s−t missing labels.

Retain the names for transition and triangle eligibility. Cardinalities alone suffice only for these aggregate counts.

## OP-MASK-01 — Exact named polynomial update

For a named mask B define P_B(z)=∏_{b∈B}(1+z_b). Define the cut-count polynomial

    Φ_H(z)=Σ_{x∈H}P_(B_x)(z) − Σ_{xy∈E(H)}P_(R_xy)(z).

The coefficient of z_D=∏_{b∈D}z_b is |V(F_D)|−e(F_D). This is a count polynomial, not an independence polynomial.

For a specified one-arm move with independent old contact set T, new core vertex set Y, full new supports, and new core-edge set E_new (edges with at least one endpoint in Y), the exact update is

    Φ_H' = Φ_H + z_a Φ_(H−T)
             + Σ_{y∈Y}P_(B'_y) − Σ_{e∈E_new}P_(R'_e).

In Φ_(H−T), keep the old masks relative to A. Proof: every old vertex not in T gains the factor (1+z_a), while vertices in T do not; every old edge avoiding T gains that factor, while edges meeting T do not. Their z_a contributions are exactly the polynomial of the induced old core H−T. New vertices and edges contribute their own terms.

Thus the old part splits into two sectors:

- cuts retaining the new arm inherit the old H cut counts;
- cuts omitting the new arm inherit the old H−T cut counts.

The operator requires the named underlying support/edge data to form H−T and check new contacts. No claim is made that the aggregated polynomial alone determines its update. The prescribed new move still needs triangle and independence checks; this formula does not choose it.

## LEM-MASK-04 — Cut slack has two exact components

For any cut graph F with applicable allowance λ, let τ(F) be its minimum vertex-cover size, so α(F)+τ(F)=|V(F)|. Then

    e(F)−|V(F)|+λ = [λ−α(F)] + [e(F)−τ(F)].

The identity is unconditional. In a legal cut both terms are nonnegative: the first is unused independence allowance, and the second is the overcount incurred by using one separate cover choice per edge. A nonnegative aggregate slack alone does not certify legality; in an illegal cut the first term can be negative and masked by the second.

For the omitted-cut convention use λ_D above, including the stronger λ_∅=K−1 for the whole core.

## LEM-MASK-05 — Edge overcount vanishes exactly for matchings

For a finite simple graph, e(F)−τ(F)=0 iff F is a matching plus isolated vertices. If it is a matching, each edge needs its own cover vertex. If two edges share a vertex, select that common vertex and one endpoint from each other edge. This gives a cover of size at most e(F)−1. Consequently zero elementary cut slack requires both a matching and α(F)=λ.

This explains why the four-label distinct-pair case is sharp: its available edges already form a matching. Mixed supports need not have this property. The lemma identifies a reason for loose cut inequalities without interpreting their slack as capacity for extra vertices.

## COR-MASK-01 — Explicit wedge savings strengthen the cut inequality

Suppose F has a specified family of p edge-disjoint wedges, each consisting of two edges with a common center. Select one center per wedge and one endpoint per remaining edge. This covers all edges with at most p+(e−2p)=e−p vertices. Therefore

    τ(F)≤e(F)−p,
    α(F)≥|V(F)|−e(F)+p.

A legal cut consequently requires e(F)≥|V(F)|−λ+p. This is a usable strengthening without first computing α(F) exactly. Wedges may share vertices but not edges. No claim is made that maximum wedge savings equal the full overcount; a three-edge star, for example, has cover size one while a single wedge certifies only one unit of saving.

## Construction status

These results supply a named update operator and necessary cut inequalities. They do not select new supports or prove that the updated graph meets its target allowance. A constructor must supply a successful move-selection rule and its legality proof. A threshold argument must additionally cover all eligible predecessors at the excluded order. No general continuation-preserving compression or new Ramsey bound is asserted.
