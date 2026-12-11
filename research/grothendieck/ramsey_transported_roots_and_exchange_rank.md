# Transported roots and cross-root exchange rank

Parents: EXTREMAL-24, ROUTE-GROWTH, ROUTE-EXTREMAL. Sources: [prior-research review](ramsey_root_growth_prior_research_clues.md), [explicit 13→17→22 construction](../chatgpt/ramsey/ramsey_quarter_turn_to_bipartite_sector_2026-11-08.md), and [neighborhood stability](../chatgpt/ramsey/neighborhood_stability_at_twenty_three.md). Here ε is four-cycle excess, not maximum exterior size.

## EXTREMAL-27 — The explicit quarter-turn/bipartite chain contains a transported quadratic root (refuted)

Claim: in the specified 17→22 construction, some retained root has degree 5 then 6 and excess 2 then 4.

Build G₁₇ from the order-13 circulant with differences ±1,±5 by adding vertices 13,…,16 as a four-cycle with supports {1,7,11}, {3,5,9}, {2,6,12}, {4,8,10}. Build G₂₂ by adding vertices 17,…,21 with old supports {13,15}, {14,16}, {1,5,8,12}, {0,3,6,10}, {0,2,4,11}, and put K₂,₃ between {17,18} and {19,20,21}. This is the prior explicit legal construction; no independence checker was rerun here.

G₁₇ has sixteen degree-five roots. Twelve have ε=1 and four have ε=3. None has ε=2. Therefore this concrete growth chain cannot realize the proposed quadratic sequence, whatever retained root is chosen. It is the same excess obstruction as order-17 catalogue record 6, now attached to an actual construction rather than an unrelated catalogue row. This does not refute EXTREMAL-24's existential choice of some other chain.

## EXTREMAL-28 — The excess increment is uniform when the root gains one neighbor in this fixed construction (refuted)

Claim: every retained root that grows from degree five to six has Δε=2, as in the original selected-row pattern. Three roots in this one construction refute uniformity:

| Retained root | ε at 17 | ε at 22 | ΔQ | ΔL | Δε |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 2 | 6 | 5 | 1 |
| 3 | 1 | 3 | 8 | 6 | 2 |
| 5 | 1 | 4 | 10 | 7 | 3 |

For these roots the old-contact term B=Σ_{w∈C∩N(a)}m_v(w) is respectively 4,4,5; the new-core term F=Σ_z binom(m'_v(z),2) is 2,4,5. Thus ΔQ=B+F holds exactly, but neither the attachment type nor its size fixes the excess increment. Old-core sizes are eleven and new-core sizes fifteen in all three cases. Measurements only count degrees and common neighbors of the explicit sources.

## EXTREMAL-29 — Order-23 incidence budgets and three-stability at one root exclude a six-regular triangle-free completion (refuted by prior explicit example)

This is the stronger local sufficiency reading of the defect equation. The prior neighborhood-stability note gives a six-regular triangle-free graph on 23 vertices whose selected root is three-stable, with support counts a₁=4,a₂=10,a₃=2. It satisfies a₁=2+Σ_{j≥3}(j−2)a_j. Its first improvement at that root has rank four. But at root a₄ the same independent seven-set gives a rank-one improvement. Thus the incidence equation and all selected-root rank≤3 tests do not settle the order. The example has α=7, not six, so it is not a Ramsey counterexample.

## EXTREMAL-30 — Zero- and one-stability at every root imply α(G)≤d for triangle-free d-regular graphs (refuted)

Take the Petersen graph as the disjoint-pair graph on the ten two-subsets of a five-element set. Replace each vertex by two independent twins, and each edge by K₂,₂. The graph is triangle-free and six-regular on 20 vertices. The four pair-labels containing a fixed ground element are independent in the Petersen graph, so their eight clones form an independent eight-set. Hence α>6.

Nevertheless every root is zero- and one-stable. Nonadjacent distinct Petersen vertices have one common neighbor; their clones have two. Twin vertices have six common neighbors. Thus every nonneighbor of a root has support size two or six, never zero or one. No nonempty independent group can have support union of size at most one. Equivalently the codegree-one obstruction graph is empty at every root. This refutes general sufficiency of the cross-root matching test, not a conjecture restricted to order 23 or including higher-rank tests.

## EXTREMAL-31 — A large independent set forces a bounded-rank improvement at some root (proved)

Let G be d-regular, d>0, with n vertices, and let I be an independent s-set with s>d. Then some root admits a neighborhood improvement of rank at most

    d − ceil(ds/(n−s)).

Proof: all ds edges incident to I end outside I. Some v∉I has t=|N(v)∩I|≥ceil(ds/(n−s)). Put Y=I−N(v). It is an independent subset of V−N[v], with |Y|=s−t. Its neighborhood U inside N(v) avoids I∩N(v), so |U|≤d−t<s−t=|Y|. Replacing U by Y improves the independent neighborhood N(v). Its rank |U| has the claimed bound.

At d=6,n=23,s=7 the bound is three. Thus a six-regular graph on 23 vertices with any independent seven-set has a rank≤3 improvement at some root. Conversely any neighborhood improvement produces an independent set larger than six. For this parameter set, all-root three-stability is therefore equivalent to α≤6. This explains why transporting the test between roots matters. It does NOT prove that all-root three-stability is impossible without further constraints; invoking the known R(3,7)=23 would supply that exclusion externally, not derive it anew.

At d=6,n=20,s=8 the bound is two, consistent with the doubled-Petersen counterexample: ranks zero and one can fail to detect the independent eight-set, but some rank-two test must detect it.

## Net change

The most direct prior construction fails the exact quadratic-root hypothesis. Even a fixed induced growth step has different excess increments at different retained roots. The useful surviving cross-root statement is a rank bound derived from degree incidence, not an empirical quadratic. It reduces what every root must pass, but supplies no new unrestricted Ramsey threshold.
