# A source-derived one-unit compatibility defect for a 23-point candidate

## Question:

Can we exhibit a genuine loss of jointly admissible capacity, rather than another arrow or exterior-dimension count?

## Answer:

Yes. A prior symbolic support cut forces ten different internal edges where degree balance allows at most nine. I replayed its finite incidence arithmetic without selecting a core graph or running a generator, optimizer, or independence checker.

This is a recovered and rechecked result, not a new general Ramsey proof. Its source is `research/chatgpt/ramsey/ramsey_r37_symbolic_obstructions.md`, case 397 and the general edge-packing inequality.

### Declared scope

Assume a hypothetical triangle-free, six-regular graph on 23 points with independence at most six. At a root, let A be its six independent arms and H its sixteen-point nonneighbor core. The root reduction to six-regularity is an external prior result, not proved by this cut.

For each named core point i let T_i be its full arm contact set. For the tested support class these are, in order,

    0, 1, 2, 3, 4, 5, 03, 12, 15, 23, 34, 45, 012, 013, 045, 245.

A string such as 03 means the set {0,3}. Core labels run from 0 to 15; arm labels run from 0 to 5. No core edges are supplied.

Each arm occurs in five supports, as six-regularity requires. Each core point must have internal degree d_i=6−|T_i|. A core edge ij is permitted only if T_i and T_j are disjoint, or it would form a triangle with a shared arm.

### A uniform obligation on each core group

If a core subset F has |F|=|union_(i in F) T_i|+1, then F must contain a core edge. Otherwise F together with the arms outside that union would be an independent seven-set.

Thus every such F requires one edge from its set of permitted internal pairs. This is a condition on actual incidence, not an assumed numerical charge.

### Ten demands that cannot share a repair edge

Put

    P={0,1,2,3,6,7,9,12,13},
    Q={4,5,8,10,11,14,15}.

The following ten subsets of P each satisfy the preceding one-unit defect condition:

| F | Permitted repair pairs |
|---|---|
| {1,2,7} | 1–2 |
| {0,2,7,12} | 0–2 or 0–7 |
| {0,3,6} | 0–3 |
| {0,1,6,13} | 0–1 or 1–6 |
| {2,3,9} | 2–3 |
| {1,3,7,9} | 1–3 or 1–9 or 3–7 |
| {0,6,9,12,13} | 0–9 |
| {2,6,9,12,13} | 2–6 or 2–13 |
| {3,6,9,12,13} | 3–12 |
| {6,7,9,12,13} | 6–7 |

The pair menus are mutually disjoint. Therefore every legal completion requires

    e(H[P])≥10.

This does not claim that the ten demands form a minimal nonface; proper subfamilies could have other obstructions.

### The available degree budget

The prescribed internal degree sums are

    sum_P d_i=38,  sum_Q d_i=28.

The handshake identity across the partition gives

    e(H[P])−e(H[Q])=(38−28)/2=5.

Only four pairs within Q have disjoint arm supports:

    4–5, 4–8, 5–10, 8–10.

Hence e(H[Q])≤4 and e(H[P])≤9. Combining the two sides gives

    10≤e(H[P])≤9.

This excludes EVERY core-edge assignment with the listed supports. It is not merely a failed attempt to fill one graph.

### General form and exact scope

For any fixed support class and partition P,Q, let q bound the possible edges in Q. If t forced-edge demands inside P have pairwise-disjoint permitted edge menus, then feasibility requires

    t≤q+(sum_P d_i−sum_Q d_i)/2.

This is a source-derived compatibility cut. The failed class has t=10 and right side nine. It demonstrates that separate contact capacity and degree balance can pass while the joint obligations overuse one internal resource.

The fresh replay checked each fixed demand's contact union, every listed repair menu, disjointness of the menus, all six arm occurrence counts, both degree sums, and the four possible Q edges. No candidate edges were chosen, and no independent-set enumeration was performed.

## Unanswered:

Can a uniform source rule derive a sufficient cut, forced triangle, or another complete incompatibility witness for EVERY eligible predecessor attachment? The prior packet reports an exhaustive finite support-pattern proof, but its coverage is still obtained by enumeration. This replay does not replace that coverage proof or supply a new unrestricted threshold.

The valuable next theorem is a coverage result for structural obstructions, paired with the already needed attaining construction. The one-unit contradiction here is an edge-resource defect, not by itself a one-vertex loss in every source family.
