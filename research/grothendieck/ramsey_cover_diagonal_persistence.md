# Diagonal support: first appearance and eventual persistence

The [signed checker](ramsey_cover_diagonal_check.py) verifies all diagonal pairs through cover size ten. The [order-ten representative check](ramsey_cover_diagonal_eleven.py) extends this to cover size eleven. It reproduces every signed coefficient at $k=10$ using weighted graph representatives rather than labeled extensions. At $k=11$ all 24,082 predicted pairs survive across 44,561 nonzero degree coefficients, with no unexpected pairs. The calculation uses 12,172 triangle-free nonroot shapes, representing 19,213,627,145 labeled graphs. Replay with `python research/grothendieck/ramsey_cover_diagonal_eleven.py` (requires `igraph` and `rustc`). The results below hold without a bound on the cover size. They do not prove absence of every intermediate gap.

Write $n=k-1$ and fix the marked root. On the other $n$ labels let $H$ be the triangle-free marked graph and let $D$ be the independent set of root neighbors. Put $e=|D|$. In a diagonal term (no pins), retain a set of free labels inducing $F$ and put $P=D\cap V(F)$. Write $i(F)$ for the number of independent sets, including the empty set. The base is $(a,b)=(i(F),i(F-P))$ if the root is free, and $(a,0)$ otherwise. The respective signs are $(-1)^{n-|F|}$ and its negative, by union inversion at zero pins. All labeling multiplicities are positive.

**First appearance.** At the least $n$ allowing a given pair, every realization uses all $n$ nonroot labels in $F$; otherwise it already realizes the pair at a smaller order. All terms for this pair have the same sign, positive for $b>0$, negative for $b=0$. Hence the pair occurs.

**Eventual persistence.** Fix an allowed $(a,b)$ with $b>0$. Among all realizations $(F,P)$ minimize $\ell=|V(F)\setminus P|$. Consider just root degree $t=n-\ell$. In any term at that degree, all $\ell$ root nonneighbors must be free: any smaller free set of nonneighbors would contradict minimality. They induce a graph $B$ with $i(B)=b$. All $t$ root neighbors form an independent set. Choose which $p$ of these are free. Let $W_p$ count the labeled choices of $B$ and attachments of these $p$ specified labels giving $i(F)=a$, with $i(B)=b$. The other $t-p$ labels independently choose any of the $b$ independent neighborhoods in $B$. This constructs every such term once. Thus for $n\ge\ell$ the signed coefficient at degree $t$ is

$$\binom n\ell (-1)^t b^t Q(t),\qquad Q(t)=\sum_{p\ge0}(-1)^p W_p b^{-p}\binom tp.$$

The polynomial is finite because $2^p\le a$. It is nonzero because its highest-index nonzero $W_p$ gives the only contribution to its highest degree. Hence only finitely many integers $t$ are roots. The pair occurs at every sufficiently large $k$.

For $(a,0)$ minimize $\ell$ across all realizations of $a$, allowing $i(B)$ to vary. At the same root degree its coefficient is the negative of the corresponding sum over positive second bases. After removing $\binom n\ell(-1)^t$, this is $-\sum_b b^t Q_b(t)$. Only finitely many bases occur ($1\le b\le a$), and the largest occurring base has a nonzero polynomial by the same highest-degree argument. Its exponential times polynomial dominates all lower bases eventually. This proves eventual persistence also for second base zero.

**Why there is still a gap in the proof.** For $(8,4)$ the minimum $\ell$ is two. Its graph $B$ is edgeless; $W_1=1$, $W_2=4$, and all other $W_p$ vanish. For $p=2$, the two old and two free-neighbor labels form a bipartite graph: among the sixteen possible cross-edge sets, precisely the four three-edge paths have eight independent sets. Thus $Q(t)=t(t-3)/8$. At $k=6$ the extremal degree is $t=3$, exactly a zero. The saved basis has coefficients 2730 and 2040 at degrees one and two, so the pair survives. To prove the full diagonal prediction one must exclude *simultaneous* cancellation at all degrees. Eventual persistence for each fixed pair is not a uniform statement over the new pairs introduced as $k$ grows.

## A bounded-base result for unbounded cover size

For **every allowed pair with $a\le16$**, there is no intermediate gap, at any cover size. The [exact certificate checker](ramsey_cover_diagonal_gap_check.py) gives a finite test of this all-$k$ statement. A triangle-free graph on seven vertices has at most 12 edges, so it has at least $1+7+(21-12)=17$ independent sets just from sizes zero, one and two. Thus only free graphs of orders zero through six are needed. They give 95 positive-second-base pairs and 16 zero-second-base pairs.

For each positive pair the checker forms $Q$ exactly, tracks its integer zeros from first appearance, and stops when its forward differences all have the eventual sign and its value has that sign strictly. The forward-difference update preserves this condition forever. There are eight exceptional (pair, row) cases. In each, another degree has a nonzero coefficient. For later exceptions it suffices to hold fixed a small number $c$ of root nonneighbors and independently sum over their triangle-free graph $B$, its free subset, and $p$ retained root neighbors. The remaining $t-p$ root neighbors, where $t=k-1-c$, have $i(B)^{t-p}$ choices. The largest exception found is $(a,b)=(15,8)$ at $k=150$: degree 146 vanishes but degree 145 survives. No full row at that size was computed.

For zero second base the checker sums the extremal coefficients across positive bases, with reversed sign. After removing a common nonzero factor the sequence is a sum of exponentials $q^t$ times polynomials of degrees $d_q$. Apply the shift differences $E-q$ in order of increasing $q$, each $d_q+1$ times. The last difference vanishes identically. In the resulting chain each entry updates to $q$ times itself plus the following entry, so a common weak sign, strict at the first entry, certifies persistence. The finite prefix before this certificate has no zero at or after first appearance for these 16 pairs. This is not a proof for unrestricted $a$.

## Two adjacent degrees suffice for an infinite family

Consider $(a,b)=(4\cdot 2^s,4)$ for any integer $s\ge0$. The least nonroot order is $n=s+2$ (an independent set count cannot exceed $2^n$), attained on the empty graph. The minimum number of free nonneighbors is $\ell=2$: their graph must have four independent sets, and on two vertices only the edgeless graph does. Put $t=n-2$. At degree $t$ both nonneighbors are retained. Write $p$ for the number of retained root neighbors. To count independent sets, choose one of the four subsets of the two nonneighbors and then any compatible subset of the $p$ neighbors. This expresses $a$ as four powers of two. Their largest is $2^p$ (choose neither nonneighbor).

If the largest is at most $2^s$, all four must equal $2^s$. Thus $p=s$ and all attachments are empty. Otherwise $p=s+1$ and the other three powers must be $2^s,2^{s-1},2^{s-1}$. The latter case requires $s\ge1$. The two nonneighbors are hit by one and two pins respectively, and their union by two. There is one common pin and one pin that hits just the twice-hit vertex. Choosing the twice-hit vertex and the two distinguished pins gives $W_{s+1}=2s(s+1)$, while $W_s=1$. No other pin count occurs.

Consequently the highest-degree test polynomial is

$$Q(t)=(-1)^s4^{-s}\binom ts\left(1-\frac{s(t-s)}{2}\right).$$

At or after birth, $t\ge s$. A zero requires $s(t-s)=2$. The only integer solutions are $(s,t)=(1,3),(2,3)$, both at $k=6$. For the adjacent degree $t-1=2$, there are three nonneighbors. They cannot all be retained, since a triangle-free graph on three vertices has at least five independent sets, not four. Thus exactly one is excluded. Grouping its contributions by the independence count $q$ on all three nonneighbors gives:

| pair | $q=5$ | $q=6$ | $q=8$ | sum at degree 2 |
|---|---:|---:|---:|---:|
| $(8,4)$ | 480 | 1080 | 480 | 2040 |
| $(16,4)$ | −120 | −240 | −120 | −480 |

The exact layer calculation in the checker verifies these six integers. This proves protection by the top two degrees for the whole family, not just a finite range. The one-sign explanation from the first example does not generalize universally: for $(12,8)$ at $k=13$, the adjacent-degree groups have opposite signs (negative for $q=8$, positive for $q=9,10,12,16$).
