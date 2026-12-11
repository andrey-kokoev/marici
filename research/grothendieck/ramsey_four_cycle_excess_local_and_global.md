# Four-cycle excess: a local counterexample and a global constraint

Parent: ROUTE-EXTREMAL; follows the [root-contact order table](ramsey_order_root_contact_counts.md). For root v put h_v=|V−N[v]|, m_v(w)=|N(v)∩N(w)|, T_v=Σ_w m_v(w), and Q_v=Σ_w binom(m_v(w),2). Thus Q_v counts four-cycles through v. For T_v=q_v h_v+r_v, let L_v=h_v binom(q_v,2)+r_v q_v and E_v=Q_v−L_v≥0. This assumes h_v>0, as in all examples here.

## EXTREMAL-20 — Every maximum-degree root of every extremal graph at K≥5 has positive excess (refuted)

The earlier order table used one selected witness at each order. A second witness at order 22 refutes the proposed universal interpretation.

Use record 190 (one-based) of `research/chatgpt/ramsey/pauli-realization-catalogues/r37_22.g6`:

    UsaCAHAQA_K?GcC`@`XHaDH_Xa@QQOKwGJKOK[G?

This is a stored extremal (3,7) witness: 22 vertices, triangle-free, α=6. That witness status and M_6=22 are existing inputs, not newly checked by the contact arithmetic here. The graph is 6-regular. Root 0 has neighbors 1,…,6. Its 15 nonneighbors each contact exactly two of these neighbors, and every one of the binom(6,2)=15 pairs occurs exactly once. Consequently h=15, T=30, Q=15=L, and E=0. The nonneighbor core has 30 edges and is 4-regular. All four-cycle concentration beyond the degree-forced minimum vanishes at this root, despite extremality.

The support pairs, in core-label order 7,…,21, are:

    15,16,14,13,12,26,36,45,25,35,34,24,56,46,23.

Here ij denotes the pair {i,j}, not the integer ij. A core edge is possible only between disjoint pairs. The full disjoint-pair graph has degree six on these 15 labels; the witness removes the following 15-cycle and keeps the other edges:

    15–26–13–25–34–12–45–16–24–56–23–46–35–14–36–15.

Thus the displayed witness also has a direct root/pair construction description. Full pair counts are uniform at the root, but which disjoint-pair edges are removed remains relevant.

## What the stored counts actually support

Counting common neighbors in the seven stored order-17 graphs gives 98 maximum-degree roots: 43 with excess one, 46 with excess two, nine with excess three. This is a catalogue measurement, not a new symbolic classification proof.

Counting the 191 stored order-22 graphs gives 3,249 maximum-degree roots. The excess histogram is:

| Excess | 0 | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| Roots | 3 | 267 | 1070 | 1299 | 502 | 100 | 8 |

The zero-excess roots are record 190 roots 0 and 5, and record 191 root 0. No graph generation, independence verification, optimization, or nonexistence checker was run. These are edge/common-neighbor counts on stored inputs. Catalogue completeness is unnecessary for the counterexample.

## EXTREMAL-21 — Local excesses obey a global four-cycle congruence (proved)

Every four-cycle contributes to Q_v at exactly four roots. Hence

    Σ_v E_v = 4·(# four-cycles) − Σ_v L_v,
    Σ_v E_v ≡ −Σ_v L_v (mod 4).

This is valid without regularity. In a d-regular triangle-free graph, all h_v=N−1−d and T_v=d(d−1), so all L_v are equal to a single L. If NL is not divisible by four, not all roots can have zero excess.

For a 6-regular graph on 22 vertices, h=15, T=30, L=15. Therefore Σ_v E_v≡−330≡2 (mod 4). Since each E_v≥0, Σ_v E_v≥2. Some root must have positive excess, even though the explicit extremal graph above has zero excess at two roots. This lower bound uses regularity, triangle exclusion, and global four-cycle counting; it does not use the independence bound or establish the best possible excess.

## Understanding change

Positive excess is not compulsory at every extremal root. It can vanish at one root while global consistency forces it elsewhere. The global condition is a contrast that the single-root degree totals do not supply. The next question is whether predecessor independence constraints strengthen this global bound enough to exclude an order; no such strengthening is claimed here.
