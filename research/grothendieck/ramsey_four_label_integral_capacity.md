# Four-label integral capacity: a source-defined bound for distinct pair supports

Parent: EXTREMAL-32–34, ROUTE-EXTREMAL. This supplies an explicit inequality missing from the fractional order-28 example, without invoking its known Ramsey exclusion. The argument is symbolic and uses no checker or optimizer.

## EXTREMAL-35 — Distinct pair-support frames obey a four-label capacity bound (proved)

Let G be triangle-free with α(G)≤K, and fix a root of degree K. Let A be its neighborhood and H its nonneighbor core of order h. Assume every core vertex has a distinct two-element support in A. For K>4,

    h ≤ min(binomial(K,2), floor[K(K−1)(K−3)/(3(K−4))]).

Fix a four-label subset J⊆A and let H_J contain the core vertices whose supports lie within J. Distinct two-subsets of four labels have just three possible disjoint pairs (the three partitions into two pairs). Consequently the available-edge graph on H_J is a subgraph of a three-edge matching. Thus α(H_J)=|H_J|−e(H_J).

Any independent set in H_J joins all K−4 arms outside J. Hence α(H_J)≤4 and

    e(H_J)≥|H_J|−4.

Sum over all four-label J. Each core vertex occurs in binomial(K−2,2) such sets. Each installed core edge occurs in exactly one, since its disjoint pair supports have a four-label union. Therefore

    e(H) ≥ h·binomial(K−2,2) − 4·binomial(K,4).

Every core vertex already has two arm contacts and has total degree at most K, so

    e(H) ≤ h(K−2)/2.

Combining and dividing by (K−2)(K−4)/2 gives the asserted bound. Distinctness also gives h≤binomial(K,2). The argument depends on both the degree-K root and distinct pair supports. It is not a bound on all triangle-free graphs.

## The fractional order-28 assignment is now excluded directly

At K=7 with all pair supports except {1,2}, h=20. Twenty-five four-label sets retain all six pair states and require at least two installed edges. Ten four-label sets contain {1,2}, retain five states, and require at least one edge. Every installed edge belongs to just one such set, so at least 25·2+10=60 core edges are required. The core degree budget permits at most 20·5/2=50. Contradiction.

In each complete quartet, its three available edges form a matching. The previous five-state obligations give the three inequalities x₁+x₂≥1, x₁+x₃≥1, x₂+x₃≥1. Their half-integral solution passes the earlier relaxation, but integrality gives x₁+x₂+x₃≥2. Thus this is a concrete local integral strengthening, not an appeal to an unspecified global obstruction or the known M_7.

## Family bounds versus the selected witness orders

| K | Maximum h from this bound and distinctness | Maximum total order in this frame | Selected witness order |
|---:|---:|---:|---:|
| 5 | 10 | 16 | 17 |
| 6 | 15 | 22 | 22 |
| 7 | 18 | 26 | 27 |
| 8 | 23 | 32 | 35 |
| 9 | 28 | 38 | 39 |

Thus the selected larger orders cannot have a degree-K root whose nonneighbors all have distinct pair supports. Singleton supports, larger supports, repeated types, or a root of smaller degree are different departures; this bound does not identify which must occur in an arbitrary witness.

At K=6,h=15 both edge bounds equal 30. Every quartet must use exactly two of its three available edges and every core vertex must have degree four within H. These are the tight conditions of the prior six-label pair-state construction. Triangle exclusion additionally constrains the edge choices across different quartets; the prior Hall/bitransversal constructor supplies compatible choices and α≤6.

## Scope

We have an attaining bound for the distinct pair-frame family at K=6 and a direct exclusion of the fractional test assignment at K=7. This explains why the unchanged complete pair-frame cannot continue above six labels. It is not a general Ramsey threshold law and does not establish tightness of the displayed bounds at K=7,8,9. Full-support families outside this frame still require analysis.
