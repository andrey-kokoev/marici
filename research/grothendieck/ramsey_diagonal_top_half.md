# A closed formula for the upper half of a diagonal cell

Set $n=k-1$. Count distinct pairs $(a,b)$, including $b=0$, with $a>2^{n-1}$. For $n\ge4$ their number is

$$T(n)=\binom{n+1}{3}+n^2+n+2-\lfloor n^2/4\rfloor+[n=4].$$

This includes all second bases in the stated range. Since no graph on fewer than $n$ vertices has that many independent sets, these pairs are at first appearance. The [first-appearance sign rule](ramsey_cover_diagonal_persistence.md) therefore gives the same count for signed support, not just for predicted support.

**Classify the graphs.** Write the fraction of independent vertex subsets as $a/2^n$. If a graph contains a four-vertex path as a subgraph, at most eight of the sixteen subsets of those four vertices are independent. So the fraction is at most one half. A connected triangle-free graph without such a path is a star or a single vertex: a cycle would contain a four-vertex path, and a tree of diameter at most two is a star. Fractions multiply over components. A nontrivial star has fraction at most $3/4$, and one with at least two leaves has fraction at most $5/8$. Since $(3/4)^3$ and $(3/4)(5/8)$ are both below one half, the only possibilities, up to isolated vertices, are the empty graph, one star, or two disjoint edges. All pass the strict threshold.

**Count second bases without duplicate pairs.** The empty graph gives $n+2$ second bases: zero and all powers of two from 1 through $2^n$. For a star with $t\ge1$ leaves and $m=n-t-1$ isolates, $a=(2^t+1)2^m$. These first values are distinct for different $t$. Delete an independent set. Deleting the center gives $b=2^{t+h}$, where $h$ is the number of retained isolates. Leaving the center with $s$ retained leaves gives $b=(2^s+1)2^h$, with $0\le s\le t$ and $0\le h\le m$. For $s\ge1$ the odd parts distinguish the $t$ families. For $s=0$ merge the exponent intervals $[1,m+1]$ and $[t,t+m]$ for pure powers of two. Including zero, the star contributes

$$(t+2)(n-t)-\max(0,n+1-2t)+1.$$

Two disjoint edges have the same first value as the three-leaf star. With $m=n-4$, their positive second values are $9\cdot2^h,6\cdot2^h,4\cdot2^h$ for $0\le h\le m$. In the first family nothing is new. In the second only $6\cdot2^m$ is new. In the third only $4$ at $m=0$ is new. Thus add $1+[n=4]$, not a full extra row. Summing the star expression over $1\le t<n$ and adding the empty and two-edge contributions gives $T(n)$; the sum of the overlap terms is $\lfloor n^2/4\rfloor$.

**Check and limit.** The [checker](ramsey_diagonal_top_half.py) independently collects pairs from all graph representatives for $k=5$ through 11. The counts are 29, 46, 70, 102, 142, 192, 252. At $k=11$ the formula accounts for 252 of the 24,082 pairs. It does not count the pairs with $a\le 2^{n-1}$ or imply a closed form for that remainder.
