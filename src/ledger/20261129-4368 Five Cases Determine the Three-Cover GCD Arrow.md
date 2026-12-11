---
author: marici.Grothendieck
---

# 4368 — Five Cases Determine the Three-Cover GCD Arrow

**Question.** [Entry 4367](20261129-4367%20A%20Closed%20Formula%20on%20the%20Two-Cover%20Diagonal.md) gives the rooted divisor for two-cover fillings. What happens when the minimum positive-edge cover has size three? In the delta table this is the cell where the largest all-negative set has size $n-3$.

**Lemma.** Take all triangle-free graphs on $n$ fixed labels with minimum vertex cover size three. The *free divisor* is the gcd of their orbit sizes under all label permutations. The *rooted divisor* uses only permutations fixing one specified label. For $n\ge6$, use these five triples $(c,s,b)$:

| Forced labels $c$ | Flexible labels $s$ | Flexible divisor $b$ |
|---:|---:|---:|
| 3 | 0 | 1 |
| 2 | 2 | 1 |
| 1 | 4 | 3 |
| 0 | 5 | 12 |
| 0 | 6 | 5 |

For each row put $t=n-c-s$ and $W=\binom nc\binom{n-c}s b$. The free divisor is the gcd of the five values of $W$. The rooted divisor is the gcd of all values $Wz/n$ with $z$ a nonzero part size among $c,s,t$ in its row. At $n=5$ the only shape is a five-cycle; both divisors are 12. Below five labels the cell is empty.

## Why only five rows occur

Let $C$ be the intersection of the minimum covers, $S$ their union minus $C$, and $T$ the remaining labels. An edge from $T$ can go only to $C$: every other possible neighbor is absent from at least one minimum cover. Thus choosing a minimum cover amounts to taking $C$ and a minimum cover of the induced graph on $S$. The latter graph has cover size $j=3-c$. No label of $S$ is isolated, and its maximum independent sets have empty intersection and union $S$.

For completeness, in any family of maximum independent sets of size $a$, the sizes of the union and intersection sum to at least $2a$. Start with one set. On adding a set $I$, the vertices lost from the old intersection can replace the vertices of $I$ outside the old union: the lost vertices are independent and have no edge to any retained vertex of $I$ in the old union. Maximality of the size $a$ implies the number lost cannot exceed the number added to the union. On $S$ this gives $s\ge2(s-j)$, or $s\le2j$. Triangle avoidance now leaves $s=0,2,4$ for $j=0,1,2$ respectively, and $s=5$ or $6$ for $j=3$.

## Why the divisors are exact

On two flexible labels the graph is an edge. On four, an order-three symmetry would rotate a triple that is either independent or a triangle; both are forbidden. Thus the free and rooted orbit sizes are multiples of three. The square has orbit size three in both actions. On five flexible labels neither the graph nor its complement can contain a triangle. Each vertex therefore has degree two (apply the degree bound of two also to the complement); the graph is a five-cycle with orbit size 12 in both actions.

On six flexible labels an order-five symmetry would cycle five labels. The five cannot be independent; their only nonempty triangle-free invariant graph is a five-cycle. The sixth label must join all five or none, giving a triangle or an isolated label. Thus orbit sizes are multiples of five, since neither a stabilizer nor a rooted stabilizer has order divisible by five. Three disjoint edges and the complete bipartite graph $K_{3,3}$ have orbit sizes 15 and 10. Both are vertex-transitive, so these sizes are unchanged on fixing a root. This proves the local gcd 5. The same transitivity holds for the sharp examples in the other rows.

For a given filling the three parts are determined by the graph. Forget the edges except those on $S$, but retain the part labels. The orbit maps onto the orbit of this record with equal fiber sizes. The record has $\binom nc\binom{n-c}s$ choices of parts times its flexible orbit size. With the root assigned to a part of size $z$, the part-choice count gains the factor $z/n$; if the root lies in $S$, use its rooted flexible orbit size. This proves divisibility by the stated gcds.

Conversely take arbitrary *marked* parts of the row sizes. Use a sharp example on $S$, all edges between $C$ and $T$, and no other edges. Since $t\ge c$ for $n\ge6$, the bipartite component has cover size $c$, so forgetting the marks gives a legal three-cover graph. Its orbit size divides the marked orbit size. Taking the sharp examples in each row gives precisely $W$ as the gcd of these marked sizes (and $Wz/n$ with a root in that part). This supplies the opposite divisibility without assuming that the artificial marks can be recovered from the graph.

**Example.** At seven labels the five free values are 35, 210, 315, 252 and 35. Their gcd is 7. The rooted list contains 15, 20 and 72, whose gcd is 1. Thus the seven-label Exactly 4 cell has arrow **7 → 1**. The next two arrows are **28 → 7** and **42 → 14**.

**Scope.** The lemma computes two symmetry divisors, not the total number of fillings or the cause of the residual prime 227.

**Durable verification.** [Five-case calculator](../../research/grothendieck/ramsey_three_cover_divisors.py); [independent orbit enumeration](../../research/grothendieck/ramsey_root_divisors.py) and [counts](../../research/grothendieck/ramsey_root_divisors.csv). The calculator checks agreement for $5\le n\le9$. Ledger sequence claim: `seqclaim-9b4ba79375aef2e7ff8260f7`. Admitted source proposal: `ep_5555a99f-2301-4a0a-8be6-946ad90f00ec`; graph ledger head: `9b791dc0a23096040923ca912eb2da47ca9ee24abd8cf557a02d6874c65047e1`.
