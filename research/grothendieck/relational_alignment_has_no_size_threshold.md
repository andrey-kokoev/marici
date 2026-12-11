# Full relational alignment alone has no finite size threshold

## Question:

Can the pair and cycle counts in the (3,k) table select a Ramsey boundary through the same alignment law at every k?

## Answer:

No finite capacity bound follows from the currently declared alignment and projector laws alone. There is a fully aligned, full-support return construction for every positive integer k. This is a symbolic control within the declared relational class, not a graph search or a Ramsey counterexample.

### 1. One fixed construction for every k

Let there be k groups with three ports each. Let J_n denote the n-by-n all-ones matrix. Set

    P=J_3/3,
    L=I_k tensor P,
    G=(J_k/k) tensor I_3,
    N=(J_k/k) tensor P.

These are defined on the retained port relations. No spatial coordinates or external alignment matrices are used. All pair transports U_gh are the identity weighted bijection of the three port names.

Direct multiplication gives

    L^2=L, G^2=G, LG=GL=N, N^2=N,
    rank L=k, rank G=3, rank N=1.

Every local projector has full support. N has full support. Every prescribed cycle transport is identity. The ranks and equations are exactly those of the declared k-group, three-port architecture.

The arrows in the separately typed stages number

    |L|=9k,
    |G|=3k^2,
    |N|=9k^2,
    total=12k^2+9k.

This construction also passes the positive-return-cycle test. Each of the 9k² closed three-step cycles has weight 1/(9k²), and their weights sum to one. Every retained arrow lies on at least one such cycle.

Thus the same relational contract admits the entire sequence 486, 651, 840, 1053, 1290, 1551, 1836 at k=6,...,12, and continues beyond it. Full alignment does not fail at any one of these sizes.

The control is not limited to literally identical stored transports. For any chosen unitary monomial maps V_g, put U_gh=V_g V_h^dagger and P_g=V_g P V_g^dagger. The same composition, projector, support, and return identities hold. The identity presentation makes the proof shortest; full alignment itself is the relevant assumption.

### 2. Higher alignment checks do not add a size obstruction in this strict model

There are binom(k,3) triangle loops. A star-based certificate needs binom(k−1,2) of them, after identities and reciprocal transports are checked. All other triangle equations follow by substitution from the star relations.

The remaining triangle equations number

    binom(k,3)−binom(k−1,2)=binom(k−1,3).

These are counts of redundant equations once the star certificate passes, not additional independent obstructions. Exact associativity and equality are part of this strict coefficient model. This statement does not replace a coherence proof for a different weak or higher carrier.

| k | Pair relations | Independent cycle conditions | All triangle-loop conditions | Remaining triangle equations after the star certificate |
|---:|---:|---:|---:|---:|
| 6 | 15 | 10 | 20 | 10 |
| 7 | 21 | 15 | 35 | 20 |
| 8 | 28 | 21 | 56 | 35 |
| 9 | 36 | 28 | 84 | 56 |
| 10 | 45 | 36 | 120 | 84 |
| 11 | 55 | 45 | 165 | 120 |
| 12 | 66 | 55 | 220 | 165 |

In particular, 55 at k=12 is not an alignment failure. It is the number of independent loop conditions that this control satisfies.

### 3. A limitation on a color decoder based only on the group relations

In the identity presentation above, simultaneous permutations of the k groups preserve all coefficients and all three stage types. They act transitively on unordered pairs of distinct groups.

Consequently any deterministic two-color decoder on GROUP PAIRS that respects these symmetries must give every pair the same color. For k≥3, the all-positive result has a positive triangle. The all-negative result has a negative k-clique. Thus the fully aligned relational carrier does not, by itself, guarantee a Ramsey-legal graph on its groups.

This is a control on that decoder and vertex interpretation. It does not exclude a different source-defined vertex construction, a larger retained incidence structure, or a carrier with additional internal relational data. It also does not assert that every relational carrier must produce a legal graph.

### 4. What this changes in the target

A count of consistency conditions cannot supply the desired exclusion unless actual source constraints make those conditions incompatible. The current flat transport law supplies consistent solutions at every size.

The original Ramsey objective therefore still needs:

1. source-defined objects that serve as graph vertices;
2. a complete, source-defined pair relation;
3. a proof that the source's legal assemblies enforce triangle avoidance and the required independent-set bound;
4. an attaining constructor and a universal obstruction at the next order.

The earlier exact rooted Hall interface remains useful because it retains actual competing demands. For allowance K and K independent arms, every independent core group I must meet at least |I| arms. The PORT-PAIR-01 counterexample shows why checking only maximum-group counts loses a genuine subset demand. These compatibility requirements cannot be replaced by global path consistency alone.

## Unanswered:

What additional INTERNAL source relation makes an attempted next-order assembly inconsistent while leaving an attaining predecessor assembly possible? It must be derived from the retained operations, not supplied as an external alignment frame or fitted to the numerical Ramsey table. The present result rules out only a threshold attributed to the flat alignment laws alone.
