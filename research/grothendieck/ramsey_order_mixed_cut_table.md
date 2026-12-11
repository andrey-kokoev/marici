# Mixed-support cut factors by label order

Same stored witnesses and selected maximum-degree roots as [the root-contact table](ramsey_order_root_contact_counts.md). The extra row 22-P is the known six-regular complete-pair frame at its distinguished root, not the first catalogue graph. All displayed roots have degree K. The table is based on edge/support arithmetic only; no independence checker or graph search was run.

Let e_st count actual core edges between support sizes s,t. Edges marked 'other' have s+t>4 and are invisible to the four-label sum. Let R_r=Σ_s binomial(K−s,r−s)a_s−r binomial(K,r), W_r=Σ_{s≤t}binomial(K−s−t,r−s−t)e_st. EXTREMAL-37 gives W_r≥R_r. Slack is W_r−R_r. The total slack equals Σ_{|J|=r}[e(H_J)−|H_J|+r]; it is not a count of spare vertices.

| N | K | a_1 | a_2 | a_(≥3) | e_11 | e_12 | e_13 | e_22 | Other core edges |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 8 | 3 | 2 | 2 | 0 | 1 | 2 | 0 | 0 | 0 |
| 13 | 4 | 4 | 4 | 0 | 4 | 4 | 0 | 2 | 0 |
| 17 | 5 | 4 | 5 | 2 | 4 | 6 | 2 | 2 | 2 |
| 22 | 6 | 4 | 7 | 4 | 2 | 11 | 4 | 5 | 6 |
| 22-P | 6 | 0 | 15 | 0 | 0 | 0 | 0 | 30 | 0 |
| 27 | 7 | 5 | 9 | 5 | 4 | 14 | 4 | 11 | 12 |
| 35 | 8 | 8 | 12 | 6 | 13 | 24 | 0 | 18 | 21 |
| 39 | 9 | 9 | 11 | 9 | 15 | 23 | 4 | 15 | 33 |

| N | R_3 | W_3 | 3-cut slack | R_4 | W_4 | 4-cut slack | Tight four-label cuts / all |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | — | — | — | — | — | — | — |
| 8 | 1 | 3 | 2 | — | — | — | — |
| 13 | 8 | 12 | 4 | 4 | 10 | 6 | 0/1 |
| 17 | 11 | 18 | 7 | 15 | 28 | 13 | 0/5 |
| 22 | 12 | 19 | 7 | 34 | 54 | 20 | 2/15 |
| 22-P | 0 | 0 | 0 | 30 | 30 | 0 | 15/15 |
| 27 | 17 | 34 | 17 | 61 | 111 | 50 | 8/35 |
| 35 | 72 | 102 | 30 | 186 | 333 | 147 | 5/70 |
| 39 | 79 | 128 | 49 | 247 | 472 | 225 | 16/126 |

Four-label edge contributions are C(K−2,2)e_11, (K−3)e_12, e_13, e_22:

| N | singleton–singleton contribution | singleton–pair contribution | singleton–triple contribution | pair–pair contribution |
|---:|---:|---:|---:|---:|
| 13 | 4 | 4 | 0 | 2 |
| 17 | 12 | 12 | 2 | 2 |
| 22 | 12 | 33 | 4 | 5 |
| 22-P | 0 | 0 | 0 | 30 |
| 27 | 40 | 56 | 4 | 11 |
| 35 | 195 | 120 | 0 | 18 |
| 39 | 315 | 138 | 4 | 15 |

Interpretation: the same extremal order 22 has both an all-pair frame saturating every triple/quartet cut and a mixed frame with substantial slack. Mixed frames reuse singleton edges across many cuts. Their large weighted totals are partly prescribed by the binomial multiplicities, not by a new growth law. Higher-support edges enter only at larger cuts. Slack in the elementary α≥n−e inequality must not be identified with extension capacity; predecessor edge minima or additional local structure could strengthen it.
