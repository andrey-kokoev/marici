# A support overlap test before filling the outside edges

Let G be triangle-free and d-regular on n vertices, with independence number at most d. Fix v, its d independent neighbors B, and H=G−N[v]. Write S_x=N(x)∩B. For a nonempty U⊆B of size q≤d−1 put

    L(U)=Σ_{x in H} max(0, |S_x∩U|−1).

Then L(U) ≤ qd − n + R(3,d+1−q). This statement does not require the supports to be distinct or to have size at most two. No catalogue is used.

Proof: The q labels have qd incident edges into their neighborhood union. To count vertices instead, subtract q−1 at the root, and subtract L(U) on H. There are no edges inside B. Thus the number of vertices outside U with no neighbor in U is exactly n−qd−1+L(U). If this reaches R(3,d+1−q), the induced triangle-free graph there contains d+1−q independent vertices, and U completes the forbidden independent set. For q=2 the excess counts exactly those outside supports containing the pair. For q≥3 it is a joint restriction on several pairs, not the separate pairwise bound.

## Six-regular case, 23 vertices

At q=3 the upper bound is 18−23+9=4, using R(3,4)=9. A support containing all three selected labels costs two. Every other support containing at least two costs at least one. Thus if a triple abc occurs, at most two *other vertices* can carry two or more of a,b,c. In particular three separate supports covering ab, bc, ca respectively, in addition to abc, force an independent seven-set, regardless of their extra labels. This forbids all four triangular faces on four labels, but also non-tetrahedral examples such as abc, abp, bcq, car. In the latter case every individual label pair is used by at most two of these four supports: the joint test is doing work invisible to those separate multiplicity limits.

Another consequence: call a pair of labels private to S if S is the only outside support containing that pair. If all three pairs in abc have another carrier, either there are three different additional carriers (excluded), or some additional carrier contains the entire triple. The latter is impossible in this particular case: by the [order-23 codegree bound](ramsey_order23_opposite_pairs.md) the maximum codegree is three, and two additional vertices sharing the root's triple would make a K₃,₃, excluded there by the 18-outside-neighbors count. Hence each triple has a private pair. This specializes the opposite-pair restriction and does not exclude every incidence design.

## Scope

This is a catalogue-free rejection test for a proposed support geometry. Passing it is not sufficient for existence, and the argument does not prove all designs fail. For general clique threshold ℓ replace 3 by ℓ in the Ramsey test on the vertices avoiding U and choose an independent U; the qd contact calculation as written assumes triangle exclusion and regularity. Without those assumptions count the actual union of the neighborhoods of U, rather than using qd and outside supports alone.
