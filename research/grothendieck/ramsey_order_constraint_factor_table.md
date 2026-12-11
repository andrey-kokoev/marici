# Label-order table with separate constraint factors

Same selected witnesses and maximum-degree roots as [the root-contact table](ramsey_order_root_contact_counts.md). Orders 17,22,27 use the first stored catalogue entry; the table does not describe every witness at those orders. All selected roots have degree K, so σ=K−d=0. Order 39 is an attaining construction at that order, not a known maximum-order graph. These are counts of stored incidences, not new independence or nonexistence checks.

Let A=N(v), H=G−N[v], h=|H|. Put D_A=Σ_{a∈A}(K−deg a), D_H=Σ_{x∈H}(K−deg x), and T=Σ_{x∈H}|S_x|. The budgets are T=K(K−1)−D_A and 2e(H)=Kh−D_H−T.

| N | K=d | Predecessor degree floor | h | D_A | D_H | T |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 2 | 2 | 0 | 0 | 2 |
| 8 | 3 | 2 | 4 | 0 | 0 | 6 |
| 13 | 4 | 4 | 8 | 0 | 0 | 12 |
| 17 | 5 | 3 | 11 | 0 | 3 | 20 |
| 22 | 6 | 4 | 15 | 0 | 4 | 30 |
| 27 | 7 | 4 | 19 | 1 | 2 | 41 |
| 35 | 8 | 7 | 26 | 0 | 0 | 56 |
| 39 | 9 | 3 | 29 | 4 | 13 | 68 |

All supports are nonempty. The full support types are distinct at each selected root: the number of types equals h and the maximum multiplicity is one. This is an observation, not a proof of universal distinctness.

| N | a_1 | a_2 | a_3 | a_4 | a_5 | Distinct full types |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 0 | 0 | 0 | 0 | 2 |
| 8 | 2 | 2 | 0 | 0 | 0 | 4 |
| 13 | 4 | 4 | 0 | 0 | 0 | 8 |
| 17 | 4 | 5 | 2 | 0 | 0 | 11 |
| 22 | 4 | 7 | 4 | 0 | 0 | 15 |
| 27 | 5 | 9 | 2 | 3 | 0 | 19 |
| 35 | 8 | 12 | 0 | 6 | 0 | 26 |
| 39 | 9 | 11 | 2 | 4 | 3 | 29 |

Among pairs of core vertices, overlapping supports forbid an edge. Disjoint supports permit an edge individually but do not guarantee a compatible joint choice. Installed means actual H edges. Unused means disjoint supports with no installed edge. Missing arm pairs are pairs in A that never co-occur in any S_x. At all selected roots those missing pairs are pairwise disjoint (maximum degree one in the missing-pair graph), not merely equal in number.

| N | Forbidden by support overlap | Individually available | Installed e(H) | Available but unused | Missing arm pairs |
|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 1 | 1 | 0 | 1 |
| 8 | 3 | 3 | 3 | 0 | 1 |
| 13 | 12 | 16 | 10 | 6 | 2 |
| 17 | 27 | 28 | 16 | 12 | 2 |
| 22 | 54 | 51 | 28 | 23 | 2 |
| 27 | 83 | 88 | 45 | 43 | 2 |
| 35 | 132 | 193 | 76 | 117 | 4 |
| 39 | 169 | 237 | 90 | 147 | 4 |

The higher independent-group requirements and cross-root identifications are not represented by a sufficient scalar in this table. Known witness legality supplies those constraints as background input; the displayed counts neither recheck them nor replace them. Reconstruction still requires the actual supports and installed edges. Missing-pair matching follows from the prior Hall argument when all neighbors of the selected root have degree K; the rows with D_A>0 require the actual observation and are not covered by that assumption alone.
