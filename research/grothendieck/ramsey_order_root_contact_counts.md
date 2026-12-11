# Order table: root contacts and predecessor-core counts

These are measurements of specified witnesses, not invariants of all graphs at an order. Select a maximum-degree root, breaking ties by the smallest stored label. Roots are zero-based. No graph search, independence verification, or nonexistence checker was run: the measurements only count stored edges and common neighbors. Existing witness status is an input.

For root v, write d=deg(v), C=V−N[v], h=|C|, and a_j=number of w∈C with |N(v)∩N(w)|=j. Set T=Σ_j j a_j. Triangle exclusion gives T=Σ_{u∈N(v)}(deg(u)−1), e(C)=e(G)−d−T. Since these selected roots have d=K, define D=d(d−1)−T=Σ_{u∈N(v)}(K−deg(u)). The predecessor-order slack is M_(K−1)−h.

| N | K=d | Root | h | Predecessor slack | e(C) | T | Neighbor degree deficit D |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 0 | 2 | 0 | 1 | 2 | 0 |
| 8 | 3 | 0 | 4 | 1 | 3 | 6 | 0 |
| 13 | 4 | 0 | 8 | 0 | 10 | 12 | 0 |
| 17 | 5 | 3 | 11 | 2 | 16 | 20 | 0 |
| 22 | 6 | 4 | 15 | 2 | 28 | 30 | 0 |
| 27 | 7 | 0 | 19 | 3 | 45 | 41 | 1 |
| 35 | 8 | 0 | 26 | 1 | 76 | 56 | 0 |
| 39 | 9 | 2 | 29 | 6 | 90 | 68 | 4 |

| N | a_0 | a_1 | a_2 | a_3 | a_4 | a_5 |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 2 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2 | 2 | 0 | 0 | 0 |
| 13 | 0 | 4 | 4 | 0 | 0 | 0 |
| 17 | 0 | 4 | 5 | 2 | 0 | 0 |
| 22 | 0 | 4 | 7 | 4 | 0 | 0 |
| 27 | 0 | 5 | 9 | 2 | 3 | 0 |
| 35 | 0 | 8 | 12 | 0 | 6 | 0 |
| 39 | 0 | 9 | 11 | 2 | 4 | 3 |

No a_j for j>5 is nonzero at these selected roots. All displayed roots see every nonneighbor by a two-step path (a_0=0); no universal claim follows. In nonregular witnesses, m_v(w) alone does not determine deg_C(w): the correct formula is deg_C(w)=deg_G(w)−m_v(w), not K−m_v(w).

## Sources

- Orders 5, 8, 13, 35: circulants with respective difference sets {±1}, {±1,4}, {±1,±5}, {±1,±7,±11,±16}.
- Orders 17,22,27: first graph6 entry in `research/chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6`, `r37_22.g6`, `r38_27.g6.gz` respectively. No catalogue-wide claim is made.
- Order 39: `research/chatgpt/ramsey/ramsey_3_10_witness_39.csv`.
- Predecessor maxima used: 2,5,8,13,17,22,27,35 at allowances 1 through 8.

Whole-graph degree populations for these witnesses are respectively: 5×2; 8×3; 13×4; 3×4+14×5; 4×5+18×6; 3×6+24×7; 35×8; 1×6+14×8+24×9. These distinguish regular examples from examples with only the selected root at degree K.
