# Label-cut inequalities: removing distinctness and admitting mixed supports

Parents: EXTREMAL-35, ROUTE-EXTREMAL and ROUTE-GROWTH. Symbolic derivations only; no new computation or checker.

## EXTREMAL-36 — The pair-support bound does not require distinct supports (proved)

Let G be triangle-free with α(G)≤K, and choose a degree-K root with neighborhood A and nonneighbor core H of order h. Assume every core support has size two, but allow repetitions. For K>4 the SAME bound as EXTREMAL-35 holds:

    h≤min(binomial(K,2), floor[K(K−1)(K−3)/(3(K−4))]).

For any J⊆A, let H_J be induced by core vertices whose supports are contained in J. Independent vertices in H_J can join all arms outside J, so α(H_J)≤|J|.

For |J|=3, any two pair supports contained in J intersect, even if repeated. Therefore H_J is edgeless and has at most three vertices. Each core vertex is counted in K−2 such triples, yielding h(K−2)≤3 binomial(K,3), or h≤binomial(K,2).

For |J|=4, use the universal inequality α(F)≥|V(F)|−e(F): select one endpoint of each edge to get a vertex cover of size at most e(F). Thus e(H_J)≥|H_J|−4, WITHOUT requiring the available-edge graph to be a matching. Every installed core edge has disjoint two-label supports, hence belongs to exactly one quartet. Sum over quartets and use the core degree ceiling exactly as before:

    h binomial(K−2,2)−4 binomial(K,4) ≤ e(H) ≤ h(K−2)/2.

This removes the distinctness hypothesis. The former assertion that distinctness was essential to the capacity bound was too strong. Distinctness gave a convenient exact local formula, not a necessary hypothesis for the lower inequality.

### Equality at six labels forces distinctness

At K=6,h=15 every three-label set contains exactly three core vertices. If f_ij counts occurrences of pair {i,j}, then f_ij+f_ik+f_jk=3 for every triple. For K≥5 these equations force all f_ij=1: subtract equations for triples sharing a pair; with at least three remaining labels the resulting pairwise sums force each difference to vanish. All multiplicities are equal, and the triple equation makes that value one. Thus distinct pair states are derived at the equality case rather than assumed.

The total-order bounds 16,22,26,32,38 at K=5,…,9 now apply to ALL size-two support assignments at a degree-K root. Repetition alone cannot evade them.

## EXTREMAL-37 — Mixed supports obey a label-cut hierarchy (proved)

Retain a degree-K root, but allow support sizes 1,…,K. Write a_s for the number of core vertices of support size s and e_st (s≤t) for the number of installed core edges between those size classes. Supports at either end of an edge are disjoint.

For each r, summing e(H_J)≥|H_J|−r over all r-label J gives

    Σ_{s≤t} binomial(K−s−t,r−s−t)e_st
      ≥ Σ_s binomial(K−s,r−s)a_s − r binomial(K,r),

where binomial(n,k)=0 when k<0 or k>n. Only pairs with s+t≤K can be edges, so other terms are omitted. A vertex with s labels lies in binomial(K−s,r−s) cuts. An installed edge with disjoint supports of sizes s,t lies in binomial(K−s−t,r−s−t) cuts.

Two explicit rows are:

    (K−2)e_11 + e_12
      ≥ binomial(K−1,2)a_1 + (K−2)a_2 + a_3 − 3 binomial(K,3),

    binomial(K−2,2)e_11 + (K−3)e_12 + e_13 + e_22
      ≥ binomial(K−1,3)a_1 + binomial(K−2,2)a_2
        + (K−3)a_3 + a_4 − 4 binomial(K,4).

Keep the edge-size classes separate. Their degree budgets are

    2e_ss + Σ_{t≠s} e_min(s,t),max(s,t) ≤ (K−s)a_s.

The same installed edge can appear in many label cuts; the binomial coefficients account for this exactly. Summing obligations as if all cuts had distinct edges would be invalid.

These are necessary inequalities, not a completeness theorem for the retained size statistics. Root triangle avoidance, exact support identities, integral edge realization, and cross-root consistency can impose further constraints.

## General root degree and the predecessor connection

For a root of degree d≤K, set σ=K−d. Supports may now have size zero. The exact local allowance is α(H_J)≤σ+|J|. The same counting proof gives

    Σ_{s≤t} binomial(d−s−t,r−s−t)e_st
      ≥ Σ_s binomial(d−s,r−s)a_s − (σ+r)binomial(d,r).

Include s=0 and restrict to disjoint-support edge types. The separate root-containing condition α(H)≤K−1 still applies.

For r<d, σ+r≤K−1. Therefore every H_J belongs to a genuinely smaller-allowance Ramsey family. If g_ℓ(m) is a proved lower bound on the edges of a triangle-free m-vertex graph with α≤ℓ, replace the elementary |H_J|−(σ+r) bound by g_(σ+r)(|H_J|). If that predecessor family is empty, the local cut is impossible. Summing these lower bounds against the exactly counted edge multiplicities is a direct predecessor-derived exclusion route. Equality would require compatible local predecessor fillings, not just equality of their numerical totals.

No new unrestricted Ramsey threshold is claimed. The gain is removal of an unnecessary hypothesis, a mixed-support extension with explicit edge accounting, and a precise place to insert predecessor information.
