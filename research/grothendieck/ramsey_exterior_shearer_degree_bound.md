# Shearer's degree bound as a uniform exterior restriction

Source: references/2609.01782v1.pdf, PDF pages 5–6, Theorem 5.1 (Shearer's bound). Let f(0)=1 and f(t)=[1+(t²−t)f(t−1)]/(t²+1). The source proves f is nonincreasing and every triangle-free graph satisfies α(G) ≥ Σ_v f(deg(v)).

## THR-12: Uniform necessary exterior bound (proved)

If α(G)≤K, every degree is at most K because each neighborhood is independent. Hence for N vertices, K≥Σ_v f(deg(v))≥N f(K). For a matched base with 2K vertices and e exterior vertices,

    e ≤ floor(K/f(K)) − 2K.

This covers every base and every exterior contact assignment. Retaining the degrees gives the sharper exact necessary inequality

    (2K+e)f(K) + Σ_v [f(deg(v))−f(K)] ≤ K.

The second term measures degree shortages, not a newly assumed regularity. With base H and exterior C, base vertices have degree deg_H(v)+|N_C(v)| and exterior vertices degree deg_C(v)+|N_H(v)|. Thus the inequality is expressed directly in the installed contacts. A positive universal lower bound on the shortage term would strengthen it; no such bound is proved here.

| K | f(K) | order upper bound | exterior upper bound |
|---|---|---|---|
| 2 | 2/5 | 5 | 1 |
| 3 | 17/50 | 8 | 2 |
| 4 | 127/425 | 13 | 5 |
| 5 | 593/2210 | 18 | 8 |

The first three order bounds match known attainable orders. At K=5 the recorded construction at 17 and exclusion at 18 give E_5=7; the degree bound leaves e=8 possible. These are symbolic substitutions, not new searches.

## THR-13: Degree restrictions force the Shearer sum above five at order 18 (refuted)

Proposed exclusion: every triangle-free graph on 18 vertices with degrees between four and five has Σ_v f(deg(v))>5. The degree range is necessary for an order-18 candidate with α≤5: the upper bound follows from independent neighborhoods; the lower uses M_4=13 on a root's nonneighbors.

Counterexample to this proposed exclusion: take vertices modulo 18 and edges at differences ±1, ±3, and 9. All steps are odd, so the graph is bipartite and triangle-free. Its degree is five everywhere. Its Shearer sum is 18·593/2210=5337/1105<5. The difference-9 edges give a perfect matching, and a parity shore has nine vertices, so its independence number is exactly nine. It is not a Ramsey witness. It shows that this degree relaxation accepts a concrete graph with the necessary degree range and cannot alone exclude the order.

One can select five matching edges as a matched 10-vertex base, leaving eight exterior vertices; the same degree relaxation still passes. The exterior matching obligations fail for this graph. Thus adding the existence of a matched base does not fix the relaxation.

The surviving question is whether the shared independent-set obligations force enough degree shortage, or a stronger obstruction, in every otherwise eligible predecessor assignment. The total-degree inequality alone does not do so.
