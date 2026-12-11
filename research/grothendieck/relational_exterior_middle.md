# The four-endpoint exterior carrier and the native intermediate stage

## Question:

Does the native 1836-arrow protocol form and retain a 1,4,6,4,1 exterior structure at its intermediate alignment stage?

## Answer:

There is an exact relational attachment from the four endpoint generators to the actual alignment stage. It can be recovered without spatial coordinates or supplied rotations. But the native stage retains only the three-dimensional contrast part. Its induced exterior ranks are 1,3,3,1,0, not 1,4,6,4,1.

Retaining one additional, internally defined common component restores the four-generator structure at that stage. This is an explicit extension of the retained data, not something already implemented by the native coefficient maps.

### 1. Recover the attachment from source relations

The source file `research/nima/inputs/proton-six-arrows.json` supplies two directed cycles on four endpoint names. The checker uses ONLY its `arrows` field, not its spatial coordinate values. The cycles generate twelve endpoint permutations.

For each generated permutation p, its image of the marked directed edge AB identifies one of the twelve native local groups. Read the block of G from the reference group to that group and multiply by twelve. This recovers a three-port transport rho(p) from actual native coefficients.

The checker verifies rho(pq)=rho(p)rho(q) for all 144 pairs. It also repeats the prior relational reconstruction and matches all 1836 native arrows. Thus the attachment uses the actual coefficient carrier, not a separate numerical example.

Let V be the free coefficient space on the four retained endpoint names, with its declared basis pairing. Start with one marked endpoint-to-port attachment, then average it over these source actions:

    T=(1/12) sum_p rho(p) e_x e_(p(A))^T.

Normalize the resulting nonzero intertwiner using its computed scalar Gram factor. The recovered map is

    J = (1/2) [ 1  1 −1 −1
                1 −1  1 −1
                1 −1 −1  1 ].

No row of this matrix is imported as an external spatial axis. It is recovered from the endpoint permutations and the stored alignment relations, with AB and x as internal reference marks. Basis pairings, coefficient conjugation, and normalization remain declared coefficient conventions, not a physical metric derivation.

For each source permutation pi(p), the checker verifies

    J pi(p)=rho(p) J.

It also verifies

    J J^T=I_3,
    J^T J=I_4−J_4/4.

Here J_4 is the four-by-four all-ones matrix. Thus J removes the uniform endpoint component and identifies the three-dimensional contrast space

    W={x in V : x_A+x_B+x_C+x_D=0}

with the native aligned fiber. The full aligned field is recovered from this fiber by the native internal transports, so this is a binding to im(G), not just an unrelated three-dimensional space.

### 2. Exterior ranks through the actual maps

The checker constructs the exterior maps by their minors and computes their ranks exactly.

| Grade | Formal four-endpoint carrier | Image through native alignment | Image through native return |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 4 | 3 | 1 |
| 2 | 6 | 3 | 0 |
| 3 | 4 | 1 | 0 |
| 4 | 1 | 0 | 0 |

The first column is the dimension of Lambda^r V. The alignment column is the rank of Lambda^r J, equivalently the surviving exterior dimensions of the aligned fiber. The final return selects one line inside that fiber, so its exterior powers vanish at grades two and above. The grade-zero scalar is retained by the exterior functor; it is not a further geometric point.

These are dimensions of linear images. They do not count proof objects, original arrow occurrences, or primitive physical parts.

### 3. What the six pair coordinates mean here

The six formal bivector coordinates are indexed by AB, AC, AD, BC, BD, CD. Define the intrinsic endpoint augmentation epsilon(e_i)=1. Contraction gives

    i_epsilon(e_i wedge e_j)=e_j−e_i.

This is also the directed-edge boundary map of the four-endpoint simplex. It has rank three. The native bivector image is exactly

    Lambda^2 W = ker(i_epsilon : Lambda^2 V -> V),

of dimension three. Thus there are six coordinate positions, but only three independent bivector modes at the native intermediate stage.

For a general four-generator bivector B, the decomposability condition is

    p_AB p_CD − p_AC p_BD + p_AD p_BC=0.

The checker verifies that this polynomial vanishes IDENTICALLY on Lambda^2 W. Every bivector in a three-dimensional space is decomposable. Consequently this Pluecker equation supplies no additional exclusion once the native contrast condition has already been imposed.

As a negative control, e_A wedge e_B + e_C wedge e_D has Pluecker value one. It cannot arise as one decomposable bivector, but it also already fails the native contrast boundary condition. This is not a new Ramsey obstruction hidden in the intermediate stage.

### 4. Retain the common component instead of discarding it

The uniform endpoint direction

    eta=(1,1,1,1)/2

is defined internally by the endpoint set and is invariant under all source permutations. It is not an external alignment frame.

Replace the lossy map J by the retained map

    Jhat(x)=(eta^T x, Jx).

The checker verifies Jhat^T Jhat=I_4. All exterior ranks are now

    1,4,6,4,1.

This produces the proposed graded carrier at the intermediate interface by keeping information that the native alignment discards. The common component is one additional retained scalar channel. Its implementation cost has not been calculated here.

This alone does not preserve all four dimensions through the final native rank-one return. If the same common channel is merely carried alongside that return, the final rank is two, not four. Full later recovery would require retaining the remaining discarded middle-stage information as well.

### 5. Counts are not the full coherence certificate

The constructed graded linear carrier does not automatically supply four specified comparison-face proofs or a tetrahedral higher filler. Exterior multiplication, the boundary relation, and exact commuting maps have been checked. A higher comparison object must also retain the relevant maps, face witnesses, and attachment conditions.

The earlier `research/nima/three-witness-retained-cone.md` gives a separate construction of such proof-bearing comparison views when each view keeps the full input packet. Its equal combinatorial counts do not by themselves identify it with these exterior powers or with the native G stage.

### Verification

Run:

    python research/grothendieck/check_relational_exterior_middle.py

All exact checks passed. The script uses endpoint incidence, native coefficient records, finite permutation composition, and exact matrix arithmetic. It uses no spatial coordinates, precomputed rotations, graph generator, independence checker, or optimizer. Shared source files and manifests are unchanged.

Source SHA-256:

    dbc3fb179092ac6b27d60482bbb30844c9a4fb9030bc065a5b1ed85a9ebebc60

Native manifest SHA-256:

    b9d6416fe3af3e7e85fcd1a9b8c48aa3e0ea142501368d726fc0601ea73b52ff

## Unanswered:

Does the intended relational carrier require the common component and the discarded intermediate modes to remain accessible? If so, the information-preserving interface must be specified and its coherence witnesses retained. No Ramsey threshold follows from the binomial dimensions alone, and the basic bivector Pluecker equation is already automatic on the actual three-dimensional native image.
