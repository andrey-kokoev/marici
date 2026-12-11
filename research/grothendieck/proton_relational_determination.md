# Relational reconstruction of all 1836 arrows without supplied geometric alignment

## Question:

Can the carrier supply its own alignment, rather than receive tetrahedral rotations from an external frame?

## Answer:

Yes, under explicit internal composition laws. A seed of 36 ORIGINAL coefficient arrows reconstructs every native typed endpoint and coefficient. The decoder receives no spatial coordinates, tetrahedral rotation matrices, or external group action. All twelve choices of internal reference group give the exact same native network.

This is a sufficient determining set, not a proved minimum. It replaces the earlier conditional three-arrow count, which treated all alignment transports as already known.

### Retained relational structure

The carrier provides twelve named groups with three ports per group and three separately typed stages. The names AB, AC, and so on, and the port names x,y,z, are used as opaque identifiers; the decoder does not interpret them as spatial points or axes. Correspondence of these port names across stages is retained data.

The decoder retains these laws, not their unknown coefficient solutions:

1. U_gh is a unitary monomial relation from the three ports of group h to those of group g. Thus it is a weighted bijection, with one nonzero coefficient per input and output.
2. U_gg=I, U_hg=U_gh^dagger, and U_gh U_hk=U_gk.
3. The alignment operator has blocks G_gh=U_gh/12.
4. L is block-diagonal, with full-support rank-one Hermitian local projectors P_g, and LG=GL.
5. N=GL.

The conjugation operation, coefficient field, normalization, stage structure, and grouping remain explicit input conventions. Bare untyped incidence alone is not claimed to imply these laws. In particular, the composition law excludes nontrivial loop holonomy. The exact native replay verifies consistency with these laws; it does not derive their necessity for every relational system.

### The 36-arrow seed

Choose any group o as an INTERNAL reference.

- For each of the other eleven groups g, retain the three nonzero G arrows from local group o to aligned group g: 11×3=33 arrows.
- Retain one complete column of the local projector at o: 3 arrows.

The retained endpoints specify the weighted bijections. Multiply the sampled G coefficients by twelve to recover U_go. No matching between different groups is supplied separately.

Thus

    33 internal alignment arrows + 3 local selection arrows = 36.

The reference is a choice within the carrier, not an external spatial frame.

### Reconstruction and uniqueness under the declared laws

The star relations and their reverses give every transport:

    U_gh=U_go U_oh.

The three local samples give w=P_o e_x, with pivot p=(P_o)_xx>0. Recover

    P_o=w w^dagger/p.

Commutation between L and G gives P_g U_go=U_go P_o. Hence

    P_g=U_go P_o U_og.

All stage blocks now follow:

    L_gg=P_g,
    G_gh=U_go U_oh/12,
    N_gh=U_go P_o U_oh/12.

Every candidate satisfying the declared laws and agreeing with the seed must obey these formulas. This proves uniqueness under the contract, not merely successful interpolation of the original data.

### Exact test

Run:

    python research/grothendieck/check_proton_relational_determination.py

The script is standalone standard-library code with exact arithmetic in Q(i sqrt(3)). It does not import the geometric assembler or its coordinates and rotations. The reconstruction function receives only the group names, the chosen internal reference, and the 36 selected original arrows. The complete manifest is used outside that function to select the seed and compare the result.

For each of the twelve possible reference groups, the reconstructed dictionary matches all 1836 native endpoints and coefficients exactly. There are no upstream producer runs, optimizer calls, or modifications to shared manifests.

Source manifest:

    research/nima/results/twelve-triangle-1836-arrows.json

SHA-256:

    b9d6416fe3af3e7e85fcd1a9b8c48aa3e0ea142501368d726fc0601ea73b52ff

### What changed from the previous tests

| Reconstruction contract | Sampled native arrows |
|---|---:|
| Geometric alignment supplied; selected common line unknown | 3, proved minimum in that prior class |
| Alignment recovered from internal weighted-bijection relations and flat composition | 36, proved sufficient here |
| No coefficient relations, with all 1836 coefficient positions independent | 1836 |

The earlier 36-sample test with twelve independent projectors was a DIFFERENT contract: it supplied alignment and relaxed global commutation. This relational test retains commutation and recovers alignment instead. Equal sample counts do not identify those tasks.

## Full alignment certificate: checking the supplied records

A subsequent exact audit checked the native records themselves, rather than only the reconstructed transports. This separates a seed that GENERATES a flat network from a certificate that the retained full network IS flat.

The twelve groups form a complete undirected comparison graph with 66 edges after inverse directions are identified. A spanning tree has eleven edges. Thus 66−11=55 independent cycles remain. For a star based at an internal group o, the 55 conditions are

    U_og U_gh U_ho=I

for unordered pairs g,h distinct from o. They test closed transport on all three ports. Together with identities and reciprocity, these equations imply U_gh=U_go U_oh and hence consistency along every path. The number 55 is a count of independent cycle checks, not 55 new arrows or a minimum determining-set size.

The fresh audit of the full native manifest passed:

- 12 identity-block checks;
- 144 unitary monomial-block checks;
- 66 reciprocal-pair checks;
- all 55 independent based-cycle checks;
- 12 local Hermitian projector checks;
- 144 local/alignment intertwining checks;
- 144 comparisons of the stored return blocks with GL.

All stage and port records were checked against the declared carrier types. The audit used only exact coefficient arithmetic, no external coordinates or rotations. It read the complete 1836-record archive. Therefore it does not show that a 36-arrow seed alone can certify an uninspected archive. The complete archive or an independently checkable proof of its omitted records is a separate evidence resource.

In this strict matrix model, associativity and exact equality allow the cycle equations to certify all paths without an infinite hierarchy of additional alignment records. A carrier with weak composition or nontrivial higher cells needs its own corresponding coherence proof; this finite matrix audit does not supply it by analogy.

## Unanswered:

Is 36 minimal when samples may be chosen freely from all three stages under this relational contract? Could fewer observations use local or return coefficients to infer part of the alignment? These questions remain open here. No equality with R(3,12), or with any other Ramsey number, follows from the sufficient count. If the intended carrier must also infer its grouping or its composition laws, those are further reconstruction tasks and have not been silently supplied by the seed.
