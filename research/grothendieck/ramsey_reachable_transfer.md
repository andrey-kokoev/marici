# The reachable graded layer and its two-order permutation formula

Histories start at the empty graph. The first letter is I. Let R_u(G) be the number of n! orders of the vertices of shape G giving word u on induced prefixes, divided by |Aut(G)|. This is the labeled population at G, not the number of shapes. Summing over u returns n!/|Aut(G)|. The deletion check counts orders by their last vertex on each shape. All ranks and relations in the [certificate](ramsey_reachable_basis_8_9.json) are rational.

| Slice | Shapes | Candidate words | Nonzero | Reachable rank |
|---|---:|---:|---:|---:|
| (8,4) | 176 | 35 | 23 | 19 |
| (9,4) | 290 | 56 | 30 | 21 |
| (9,5) | 1117 | 70 | 53 | 48 |

## Relations at (8,4)

Twelve candidate words are zero (listed in the certificate). The four other dependencies all descend from earlier slices. On five labels at grade two the only shape is the five-cycle: each vertex has at most two neighbors and at most two nonneighbors by the two triangle exclusions. Every three-label prefix already has grade two. There are as many edges as nonedges for the first pair. Thus IISSS and ISISS each give 60 orders, or six labeled histories, all on that one shape. Appending IIS or ISI gives the two unit-coefficient relations at (8,4).

Write b1=IIISSSS, b2=IISISSS, b3=IISSISS, b4=IISSSIS. As population vectors on the **nine seven-label grade-three shapes**, the order counts give

```
20 R_ISIISSS = −37 R_b1 + 58 R_b2 − 12 R_b3 + 18 R_b4
10 R_ISISISS = −29 R_b1 + 36 R_b2 −  4 R_b3 + 16 R_b4.
```
Appending I gives the other two relations at (8,4). These identities can be checked by the last-vertex decomposition; no claim of a bijection for the signed identities is made. Any suffix acts linearly, so it preserves an exact prefix relation.

## Closed change of basis from two orders

There is a permutation formula for the reachable transition coefficients that does not require a choice of shape columns. At any slice define H(u,v) as follows. Fix the ordinary order on n named labels. Sum over all permutations π the number of triangle-free fillings whose ordinary prefixes have word u and whose π-prefixes have word v. This is a closed sum: apply the [graded-layer inclusion–exclusion formula](ramsey_closed_graded_layer.md) to both chains of subsets simultaneously, differencing the cap on each required grade. On a given shape there are R_u(G) labeled fillings satisfying the first chain, and |Aut(G)| R_v(G) orders satisfying the second. Hence

```
H(u,v) = Σ_G R_u(G) |Aut(G)| R_v(G).
```

This is a positive-definite inner product on shape populations restricted to the reachable rows. A basis B can thus be specified by taking the first candidate words in lexical order that keep the corresponding principal Gram determinant nonzero. For arrow e, use basis B' of the destination slice. The row of transition coefficients for source basis word u is exactly

```
H(ue, B') H(B', B')^{-1}.
```

Only permutation sums, grade constraints on specified subsets, and finite determinants occur. This also specifies a basis without first knowing linear relations by inspection. It does not give a short description of all ranks as a function of n and a. In the checked slices all 19 appended words for each arrow are already destination basis elements, so both maps are coordinate inclusions. The [calculator](ramsey_reachable_word_basis.py) uses exact order counts and verifies all transitions against the independently obtained 8-to-9 shape table.

Since unmarked future words span the full dual on (8,4), the reachable-by-observable (past/future) rank there is exactly 19. This last inference is not asserted for the two nine-label slices without an observability check there.
