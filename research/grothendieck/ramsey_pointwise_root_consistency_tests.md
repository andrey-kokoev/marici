# Tests of pointwise root consistency before mixing

Parent: ROOT-MIX-07. The conjecture remains open. This packet proves cases, narrows the next source domain, and records one unsuccessful counterexample attempt. Stored witness legality and the stated predecessor maxima are inputs. Only degree/contact records and induced edge lists were inspected; no new independence checker, optimizer, or nonexistence search was run.

## ROOT-MIX-08 — Positive cases: every d≤2, and every K≤4

Every actually legal graph satisfies the pointwise predecessor floor, since deleting a vertex and its neighbors leaves allowance K−1. Consequently the attaining constructions in ROOT-MIX-02 remain in the strengthened candidate family. For every K and d≤2 they attain core order M_(K−1), which is also the upper bound for every candidate and mixture.

At K=3,d=3, ROOT-MIX-06 removes all five-point cores and the four-point attaining core remains. Thus exact equality holds there.

At K=4,d=4, the known order-13 construction is four-regular and has an eight-point predecessor core. It attains the absolute predecessor bound M_3=8. At K=4,d=3, use the order-12 construction in CONSTR-PENT-01, but choose cycle point 3 as root. Its degree is three, so its nonneighbor core has order eight. The graph is legal at allowance four and therefore satisfies every pointwise floor. This again attains M_3=8.

Together with d≤2 these cases prove ROOT-MIX-07 for all K≤4. They are scoped positive results, not a proof for arbitrary K. The first unsettled parameter cases are K=5 and d=3,4,5.

## ROOT-MIX-09 — A pointwise contact-mass restriction

For a candidate with root degree d, core order q, and predecessor maximum M=M_(K−1), the full order is n=1+d+q. The strengthened floor is

    ell=q+d−M.

Each arm has at least max(0,ell−1) core contacts. Each core point x has at most K−deg_H(x) arm contacts. Therefore every candidate satisfies

    d max(0,ell−1) ≤ Σ_x |S_x| ≤ Kq−2e(H).

This inequality is imposed on each actual candidate, not only on averages.

For K=d=5 and q=13, every predecessor core of order 13 and allowance four is four-regular: the upper degree bound is four, and M_3=8 gives the lower bound 13−1−8=4. Thus e(H)=26 and the right side is 65−52=13. The pointwise arm lower bound is 5·4=20. No such candidate exists.

The strengthened degree-five-root family consequently has q≤12. The known order-17 degree-five-root witness attains q=11. Any counterexample to ROOT-MIX-07 at this interface must use positive weight on actual q=12 candidates; it cannot use q=13 cores.

## ROOT-MIX-10 — A q=12 candidate passes every pointwise floor but fails the attempted mixture

### Source and actual candidate

Use line 5 of `research/chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6`, whose graph6 string is

    PGD?OkeO_WAEGQobP_s`cgU?

The stored graph is a legal order-17 predecessor witness at allowance five. Its degree-four root 0 has arms 13,14,15,16 and a core on 1,…,12. Therefore that core H is triangle-free with α(H)≤4. Its core adjacency is:

    1: 2,5,9          2: 1,8,12
    3: 4,7,11         4: 3,6,10
    5: 1,7,8,10       6: 4,7,8,9
    7: 3,5,6,12       8: 2,5,6,11
    9: 1,6,11        10: 4,5,12
   11: 3,8,9         12: 2,7,10.

Keep this entire core and the root. Use five arms with the following exact contact sets:

    A: {1,6,11}
    B: {2,10,11}
    C: {4,5,12}
    D: {3,8,9,12}
    E: {7,9,10}.

Each displayed contact set is independent by the edge list, so the whole rooted candidate is triangle-free. Every core point has a contact. Each core point retains its original total degree, four or five. The root has degree five, and the five arms have degrees four, four, four, five, four. Thus every vertex meets the order-18 predecessor floor 18−1−M_4=4 and the ceiling five. This is an actual member of the strengthened unrestricted candidate family, not a fictional response vector.

It is not a legal final graph. For example, arms A,C together with core points 2,3,9,10 form an independent six-set. This does not refute ROOT-MIX-07: the averaged budget is still a required gate.

### Exact two-arm responses

Deleting the neighbors of each selected pair of arms gives the following independent-set sizes. The values follow from the displayed paths, forests, isolated points, and the source bound α(H)≤4; they are not outputs of a new verifier.

| Selected pair | Residual vertices | p_H(pair) |
|---|---|---:|
| AB | 3,4,5,7,8,9,12 | 4 |
| AC | 2,3,7,8,9,10 | 4 |
| AD | 2,4,5,7,10 | 3 |
| AE | 2,3,4,5,8,12 | 3 |
| BC | 1,3,6,7,8,9 | 3 |
| BD | 1,4,5,6,7 | 3 |
| BE | 1,3,4,5,6,8,12 | 4 |
| CD | 1,2,6,7,10,11 | 4 |
| CE | 1,2,3,6,8,11 | 3 |
| DE | 1,2,4,5,6,11 | 4 |

For example AD is a four-point path plus an isolated point; AE is a four-point path plus an edge; BC and CE have perfect matchings on their six residual vertices; BD is a five-point path. The four-valued rows either have an explicit four-set or are bipartite on seven vertices, with the source allowance supplying the upper bound four.

The average over all named arm relabelings is therefore 7/2 at each two-arm coordinate. The budget is three.

### Why the selected low/high mixture fails

Use the first stored order-17 witness, rooted at point 3, as the low candidate. Its arms are 6,8,13,15,16 and its core has order eleven. This legal witness satisfies every strengthened domain predicate. Every two-arm residual has independence exactly three. Equivalently, its three-label supported cuts are:

| Retained labels J | Core shape |
|---|---|
| 6,8,13 | three-point path plus isolated point |
| 6,8,15 | edge plus two isolated points |
| 6,8,16 | three isolated points |
| 6,13,15 | three isolated points |
| 6,13,16 | four-point path plus isolated point |
| 6,15,16 | three-point path plus isolated point |
| 8,13,15 | three-point path plus isolated point |
| 8,13,16 | three-point path plus isolated point |
| 8,15,16 | four-point path plus isolated point |
| 13,15,16 | four-point path plus isolated point |

Mix the symmetrized low state with positive weight t on the symmetrized high state. Each two-arm response becomes

    (1−t)·3+t·(7/2)=3+t/2>3.

The attempted counterexample therefore fails a declared budget condition for every t>0. This does not exclude other low/high candidates or more complicated mixtures.

## Status

ROOT-MIX-07 is neither proved nor refuted in general. It now has proved small-allowance cases, a universal d≤2 case, and an explicit surviving high-order candidate whose simplest mixture fails for a known reason. The counterexample search has not been promoted into a proof of absence.

The next focused question at K=d=5 is whether other actual q=12 candidates can meet the averaged two-arm constraints, possibly with lower-order candidates that supply strict slack. Such a result would still require checking every remaining budget coordinate and a complete-family actual upper bound. The previously established M_5=17 supplies that calibration upper bound; no new threshold is asserted.
