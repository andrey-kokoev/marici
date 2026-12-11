---
author: marici.Grothendieck
---

# 4404 — Exclusive Arm Collisions Give the First Pair Loss

**Delta since [4403](/research/ledger/20261130-4403-fixed-outside-size-gives-one-formula-across-saturated-degrees/).** Fix $m$ labeled outside vertices and $a$ labeled arms. A row is the independent outside set joined to one arm. The previous leading correction counted uncovered vertices. Once every vertex is covered, the next obstruction is a collision: two vertices use the same arm and no other. We can count the boards lost to this obstruction exactly, then separate the leading loss for each larger witness size. All formulas below sum over triangle-free outside graphs $B$; they apply directly to children for $a>m$, when the root imposes no further restriction.

## Pair loss without counting a board twice

For an independent set $X$ the Hall test requires at least $|X|$ rows to meet $X$. Among covered boards a failed pair consists precisely of two vertices that each use just one row and whose rows agree. Their common row already implies they are independent. Let $D$ be **all** vertices using just one row. Partition $D$ by which row they use. There is a pair failure exactly when at least one block has size greater than one.

This gives a positive sum on each $B$. Choose $D$ and a partition of $D$ into $s\le a$ nonempty independent blocks, at least one nonsingleton. Assign distinct row labels to the blocks in $(a)_s=a!/(a-s)!$ ways. Fill the other columns so that every vertex outside $D$ occurs at least twice: a row with block $C$ may add any independent subset outside $D$ avoiding the neighbors of $C$; an unassigned row may add any independent subset outside $D$. Every covered board with a failed pair has exactly one such description. Even a block of four vertices, with six pair witnesses, contributes only once.

**Three outside vertices, by hand.** Mark a failed pair (three choices) and its only arm ($a$ choices). The third vertex must be covered. If it joins neither endpoint in $B$, choose any nonempty set of its arms: $2^a-1$. For each of the three other choices of its incident edges it cannot use the marked arm, giving $2^{a-1}-1$ choices. Only the board where all three vertices use the same sole arm is counted three times instead of once. Thus the exact loss after coverage is

$$3a\big[(2^a-1)+3(2^{a-1}-1)\big]-2a=15a\,2^{a-1}-14a.$$

At $a=5$ this is **1130**, not the number of failed-pair incidences.

## Leading coefficient by smallest failed size

Let $D_{m,k}$ count boards whose smallest failed independent set has size $k$. Use $E_{h,j}(a)=\binom aj h^{a-j}$ as in 4403. For $1\le k\le m$, the entire largest-base contribution to $D_{m,k}$ is

$$\binom mk\left(\sum_P s(P)^{m-k}\right) E_{2^{m-k},k-1}(a),\qquad
s(P)=\sum_{Y\subseteq X}2^{\#\{i:P_i\cap Y=\varnothing\}}.$$

Here $X$ is a fixed labeled $k$-set and $P=(P_1,\ldots,P_{k-1})$ ranges over ordered nonempty subsets of $X$ such that every proper subset of $X$ meets at least as many rows as its size. For $k=1$ this is the empty list. For $k\ge2$ each $(k-1)$-subset must meet all $k-1$ rows.

**Proof.** Subtract the count passing all tests through size $k$ from the count passing all tests through size $k-1$. In the inclusion–exclusion expansion only failure families containing a $k$-set survive. The rows that avoid the union $U$ of the specified failures have $I(B-U)\le2^{m-k}$ choices. Equality requires $U=X$, a single $k$-set, and $B-X$ edgeless. Terms at this base therefore enforce failure of $X$ and success of every proper subset of $X$; failures involving another vertex affect only smaller bases. Precisely $k-1$ rows must meet $X$: there are fewer than $k$ by failure and at least $k-1$ by the smaller tests. Choose their labels and read their intersections in label order to get $P$. Each remaining outside vertex chooses its neighbors $Y$ in $X$ and may enter any of the exceptional rows missing $Y$. This gives $s(P)$ choices per vertex, independently, because both $X$ and its complement are independent. All other rows are arbitrary subsets of the complement. This proves the coefficient, including the absence of any other term at that base. It is not in general the whole loss.

* For pairs there is one pattern: the sole exceptional row contains both vertices. Then $s=5$, giving $\binom m2 5^{m-2}a(2^{m-2})^{a-1}$.
* For triples both exceptional rows have size at least two, and their union is the triple. Both can be full (one pattern, $s=11$), one full and one pair (six, $s=12$), or two distinct pairs (six, $s=13$). For $m=k=3$ there is no smaller-base remainder. The triple loss is exactly $13\binom a2$.

**Independent checks.** At $m=3,a=5$ there are 50401 accepted boards; smallest failures of sizes one, two and three account for 13810, 1130 and 130 more boards. At $m=4,a=6$, the four losses are 12011411, 980322, 145395 and 20180; 40754574 boards survive. `python research/grothendieck/ramsey_minimal_hall_layer.py` checks the symbolic leading coefficients against truncated inclusion–exclusion for all $k$ through $m=4$. Separately it counts boards by the family of outside subsets matchable to the row prefix, using no failed-set expansion. It also checks the positive pair-partition sum against this matching count on each outside graph. `ramsey_fixed_outside_series.py` still checks the earlier strips and candidate boundary.

**Scope.** The positive partition sum answers the exact pair-loss question. The general leading coefficient does not give an exact all-base formula for the higher layers without further corrections from other outside vertices. Sequence claim: `seqclaim-77c59cd87d0890ce52a49804`. Admitted source proposal: `ep_c9e5533e-4bc8-4614-84f4-d224f3effe34`.
