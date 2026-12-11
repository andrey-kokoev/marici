# The first mixed-parity bottom degree

Order the tests by cover size $k$, not by the numerical value of $a$. The first diagonal with a zero at the highest feasible degree and both signs feasible at the lowest degree is $k=8$. Its unique such pair is $(48,8)$. The bottom does **not** cancel. This example has six binary carries, not two.

## Parity and a two-endpoint test

For $b>0$ let $W_{c,p}$ count labeled free realizations on specified disjoint sets of $c$ nonneighbors and $p$ neighbors of the root. The nonneighbors induce $B$ with $i(B)=b$. Together the $c+p$ vertices induce $F$ with $i(F)=a$. A realization fits row $n=k-1$ if $c+p\le n$. It permits exactly the root degrees $p,\ldots,n-c$: the excluded labels can be padded as isolated vertices or root neighbors. Thus the lowest feasible degree is the least feasible $p$ and the highest is $n$ minus the least feasible $c$. At the bottom, every root neighbor is free, and the sign is $(-1)^{n-p-c}$. The parity test is therefore on the **set of feasible orders $c$ at the minimum $p$**, not all orders with independence count $b$.

There is a useful local test when the two endpoints differ by exactly one. Write $p$ for the lowest degree and $\ell$ for the least feasible $c$, so $n=p+\ell+1$. Then the two coefficients, including signs, are

$$\begin{aligned}
C_{\rm top}^{\rm basis}&=\binom n\ell\big(W_{\ell,p+1}-(p+1)b\,W_{\ell,p}\big),\\
C_{\rm bottom}^{\rm basis}&=\binom np\big(W_{\ell+1,p}-(\ell+1)a\,W_{\ell,p}\big).
\end{aligned}$$

These are coefficients in the diagonal basis, not fixed-start finish counts. At either end at most one label can be excluded. At the top it is one of the $p+1$ root neighbors; its neighborhood on $B$ has $b$ choices. At the bottom it is one of the $\ell+1$ nonneighbors; its neighborhood on **all of $F$** has $a$ choices. Each exclusion reverses the sign. This proves both formulas, treating an absent realization count as zero. Thus simultaneous cancellation at width one would require two specific integer equalities, not merely a mixture of parities.

## The first case

For $(a,b)=(48,8)$, $p\ge3$ since $a\le b2^p$, and $\ell\ge3$ since $b\le2^\ell$. Both bounds are attained together. The three needed counts are $W_{3,3}=9$, $W_{3,4}=288$, $W_{4,3}=144$. For $c=3$ the nonneighbors are edgeless; for $c=4$ their graph must be a four-vertex path (12 labelings). The counts can be checked just by assigning types to the free pins. Substitution gives

| degree in row $k=8$ | free contribution | one exclusion | result |
|---:|---:|---:|---:|
| 4 (top) | 10,080 | −10,080 | 0 |
| 3 (bottom) | 5,040 | −60,480 | −55,440 |

In fact these endpoints never vanish together for this pair at any size. The other nonzero weight for $c=3$ is $W_{3,5}=690$ (no $p>5$ is possible). The extreme-degree polynomial, after removing the nonzero factor $(-1)^3 8^{-3}\binom t3$, is $(t-4)(69t-1359)/128$. Only $t=4$ is an integer zero from birth onward, and that is the row above.

## A two-carry exclusion that applies at every cover size

For two carries and $b\le14$, **top cancellation and a mixed-parity bottom cannot coexist**. Here is a structural test rather than a scan in $k$.

Write $m=\lfloor\log_2 a\rfloor$. Two reverse binary splits give only $p=m$ or $m-1$. If only one pin count fits the row, all top-degree contributions have the same sign (fixed $p$ and fixed number of retained nonneighbors). If the top cancels, the bottom therefore has $p=m-1$.

At that smaller pin count, a free nonneighbor graph $B$ with **at least two isolated vertices and more than two vertices is impossible**:

* If a vertex $u$ is untouched, each independent subset of vertices outside its closed neighborhood gives two equal powers by toggling $u$. These are disjoint pairs of summands. Each pair costs a binary carry, so there can be at most two pairs. Thus $u$ has at most one nonneighbor. No graph with at least two isolates and more than two vertices has such a vertex.
* Otherwise the largest summand $2^p$ is unique. The two splits must have split $2^m$ and then one of its halves. Consequently the exponent $p-1$ occurs twice or three times, and no exponent below it repeats. There must be at least two vertices hit by just one pin: without two such vertices at most one nonempty subset could have exactly one hit. Pick two, $u,v$. They must dominate $B$. Indeed, suppose a third vertex $w$ is adjacent to neither. If $u,v$ use the same pin, adding either to $w$ gives equal hit counts, forbidden if the count is at least two; otherwise $u,v,w$ give at least four one-hit sets (the shared pin has independent neighbors). If they use distinct pins and neither hits $w$, adding either to $w$ again gives the same count of at least two. If one hits $w$, adding that vertex to $w$ leaves the count unchanged. This is a forbidden repetition unless $w$ has only that one hit; then $w,u,v$ and the pair sharing that pin give at least four one-hit sets. A dominating pair cannot exist in a graph with two isolated vertices and more than two vertices: it would have to consist of the two isolates themselves.

For $b\le14$ all possible graphs $B$ have at most six vertices (at seven vertices Mantel's bound gives at least 17 independent sets). Among these small shapes only $b=8,12$ admit two different orders: respectively orders 3/4 and 4/5. At the smaller order the graph is edgeless on three vertices or one edge and two isolates. Both are excluded by the lemma. Thus at $p=m-1$ only one order remains for each $b\le14$. In any row with a top zero, the bottom terms have one sign. The first possible second base not covered by this argument is 15, not a proven exception.

## Scope

The [checker](ramsey_diagonal_endpoint_test.py) computes feasible degree endpoints before testing the signed coefficients; a zero coefficient must not move the endpoint. With `--through-ten` it checks the 17 top-zero cases in rows 1–10. Six have both bottom parities; none has bottom coefficient zero. None of the six is a two-carry pair. This establishes neither a general mixed-parity noncancellation theorem nor the existence of a mixed-parity two-carry exception.