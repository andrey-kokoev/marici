# Products and leaf additions in the diagonal difference

At the step from cover size 10 to 11, each new first value or positive pair first occurs on a graph of order ten. For a disjoint union, independent sets and independent deletion sets both split by component. Thus positive pairs multiply coordinate by coordinate: $(a,b)(c,d)=(ac,bd)$. For each order split $h+(10-h)$ take the products of all positive pairs realized at those exact orders. Remove old pairs and products already counted at a smaller $h$. For first values do the same with the first coordinate alone; these give the new formal zero-base pairs. Do not count a graph shape as a distinct pair.

|Smallest usable side of a split|New first values|New positive pairs|
|---:|---:|---:|
|1|78|7650|
|2|16|1232|
|3|6|527|
|4|1|193|
|5|5|201|
|No split; a connected graph with a leaf works|33|5661|
|No split and no leaf possible at birth|0|178|
|Total|139|15642|

For a leaf extension, let $F$ be the old graph, $v$ its attachment vertex, and $x$ the new leaf. The new first value is $i(F)+i(F-v)$. If the independent deletion set contains $x$, its other vertices form an independent set $Q$ avoiding $v$, and the second value is $i(F-Q)$. Otherwise $Q$ is the whole deletion set and the second value is $i(F-Q)+i(F-(Q\cup\{v\}))$. These identities follow by separating independent sets that omit and contain the leaf. They require the deletion counts from the *same* marked graph, not unrelated values drawn from the preceding row.

The [checker](ramsey_diagonal_component_delta.py) constructs the product sets from smaller orders and compares the resulting new pairs with graph representatives split by smallest component order. It checks leaf availability directly on connected representatives. Requires python-igraph. The counts concern realizability at first appearance, not multiplicities of representations. The 178 exceptions have no disconnected or leaf-bearing realization at order ten. No claim about their proportion at later orders follows from this calculation.

**A second reduction.** All 178 residual positive pairs admit a realization with nonadjacent twins (two vertices with identical open neighborhoods). Only 16 admit an articulation and 174 admit a degree-two vertex. These are tests of existence over all witnesses for a pair. If a twin class of size $t$ has common neighborhood $N$ in the rest $F$, then $a=i(F)+(2^t-1)i(F-N)$. For an independent deletion set with old part $Q$ and $s$ deleted twins, $b=i(F-Q)+(2^{t-s}-1)i(F-(Q\cup N))$. Require $Q\cap N=\varnothing$ if $s>0$. This compresses the class without confusing deletion of some twins with deletion of them all.

At nonroot orders 2 through 10 the numbers of new positive pairs with **no** disjoint, leaf, or twin realization are respectively 0, 0, 0, 1, 2, 1, 3, 2, 0. All nine exceptions admit a degree-two realization. Thus through cover size eleven the four constructions cover every new positive pair beyond the trivial orders. This is a last-step reduction: the smaller marked graphs used by a construction need not themselves be first appearances. No claim for all orders follows.
