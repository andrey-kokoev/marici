# Two adjacent degrees suffice on every one-carry diagonal base

**Claim.** Suppose a positive pair $(a,b)$ is realizable and $b-\operatorname{popcount}(a)=1$. In every row at or after first appearance, the inside-root diagonal coefficient is nonzero at its highest feasible root degree or at the degree immediately below. This is a statement about signed coefficients, not just allowed forms. We use the zero-pin signs from [diagonal persistence](ramsey_cover_diagonal_persistence.md).

### 1. The smaller pin count forces a star

Write $n=k-1$, $m=\lfloor\log_2 a\rfloor$. Let $B$ be the induced graph on the **free root nonneighbors**, and let $p$ be the number of free root neighbors. These neighbors are independent. For each independent $D$ of $B$, let $\lambda(D)$ be the number of subsets of the $p$ neighbors avoiding all neighbors of $D$. It is a power of two, and $\lambda(\varnothing)=2^p$. We have $i(B)=b$ and $\sum_D\lambda(D)=a$.

The multiset of powers is obtained from the binary digits of $a$ by splitting exactly one digit into two equal halves. Thus $p=m$ or $m-1$. If there is just one feasible $p$, minimize the number of free nonneighbors for that $p$. This realization fits at birth, and padding with excluded root neighbors attains the top degree thereafter. At that degree the number of free vertices is fixed; there is no cancellation. The same argument covers zero carries.

Consider a realization with $p=m-1$. It splits the highest digit: the maximum summand occurs twice or three times; **no smaller summand repeats**. Call a vertex of $B$ untouched if it has no free root neighbor. The sets with maximum summand are exactly the independent sets of untouched vertices. Thus there is either one untouched vertex, or two adjacent untouched vertices. Every touched vertex must be adjacent to every untouched vertex: otherwise its singleton and its pair with a nonadjacent untouched vertex give the same smaller summand. With one untouched vertex, triangle-freeness makes all its other vertices independent. With two adjacent untouched vertices there can be no other vertex, since it would complete a triangle.

Hence $B$ is a star (including a single vertex or a single edge), with an untouched universal vertex $u$. If its order is $\ell$, then $b=2^{\ell-1}+1$. This fixes $\ell$ and is greater than the maximum $2^{\ell-1}$ possible on one fewer vertex. Consequently this realization attains the absolute minimum order of $B$. Also

$$a-2^m\le 2^{m-1}.$$

Indeed, with exactly two maximum summands, the rest are distinct lower powers and their sum is strictly less than $2^{m-1}$. With three, the graph is just the edge on the two untouched vertices, so there are no smaller summands. In that case equality holds.

### 2. Top cancellation fixes the ratio

Put $t=n-\ell$. At degree $t$ all $\ell$ nonneighbors are free. Let $W_-,W_+$ count the labeled realizations on these labels and specified sets of $m-1,m$ free root neighbors, respectively. Each remaining (excluded) root neighbor independently chooses one of the $b$ independent neighborhoods on $B$. The signs of the two classes are opposite. If the top cancels, both classes occur, $t\ge m$, and

$$\frac{W_+}{W_-}=\frac{bm}{h},\qquad h=t-m+1\ge1.$$

This follows by equating $W_-\binom{t}{m-1}b^{t-m+1}$ and $W_+\binom{t}{m}b^{t-m}$. Since a smaller-pin realization fits at $n=\ell+m-1$ and neither class can fit earlier, there is no separate early-row case.

### 3. The next degree has a strict surplus

At degree $s=t-1$, there are $\ell+1$ nonneighbors. Either all are free, or one is excluded. All-free terms can have only $p=m$, since every smaller-pin realization has exactly $\ell$ free nonneighbors. Their sign is $(-1)^{s-m}$, **the same** as the sign of the one-excluded terms with $p=m-1$. If $s=m-1$, only the latter terms are possible and nonzero. Assume henceforth $s\ge m$.

Fix which nonneighbor is excluded and call it $z$. Its neighborhood in the free $B$ is an independent set $D$. For a given realization with $p$ free neighbors, $z$ has $\lambda(D)$ choices of attachments to these free neighbors. Every excluded root neighbor has independently

$$q_D=b+i(B-D)$$

choices on $B+z$: it either misses $z$, or meets $z$ and must avoid $D$. Thus each realization contributes a magnitude proportional to $\binom{s}{p}\sum_D\lambda(D)q_D^{s-p}$. Average this sum within each class of labeled realizations. Divide both class totals by $W_-\binom{s}{m-1}$, omitting common positive label factors. Write $d=s-m+1\ge1$. The smaller class now contributes the average of $\sum_D\lambda(D)q_D^d$; the opposing larger class contributes the average of $\sum_D\lambda(D)q_D^{d-1}$ times

$$\rho=\frac{W_+\binom{s}{m}}{W_-\binom{s}{m-1}}=b(1-1/h)<b.$$

* For $D=\varnothing$, $q_D=2b$ in both classes. The smaller contribution is $2^{m-1}(2b)^d$, strictly greater than $\rho\,2^m(2b)^{d-1}$.
* Among nonempty $D$, the smaller class can take $D=\{u\}$ alone. Since $u$ is untouched and universal in $B$, this gives $\lambda(D)=2^{m-1}$ and $q_D=2b-1$. In the larger class, every nonempty $D$ has $q_D\le2b-1$, and **all** its nonempty $\lambda(D)$ together sum to $a-2^m\le2^{m-1}$. Even their combined contribution is at most $\rho\,2^{m-1}(2b-1)^{d-1}$, strictly less than the smaller class's single witness (here $b>1$).

Both inequalities hold under averaging, without assuming the two classes have the same distribution of shapes. The excluded-vertex terms therefore have a strict surplus of the smaller class's sign. Adding the all-free terms cannot remove it. This proves the claim.

**Example, not an input.** For $(a,b)=(24,3)$ the free nonneighbors form an edge. $W_-=1$ and $W_+=6$. At $k=8$ the top degree is five and cancels. Direct signed enumeration gives $0$ at degree five and $38{,}640$ at degree four. Both the independent fixed-layer calculator `ramsey_cover_diagonal_gap_check.py` (`signed_at(8,2,24,3)` and `signed_at(8,3,24,3)`) and the full diagonal checker give those values.

**Limit.** This does not address arbitrary carry counts. With a second carry, repetitions can occur below the maximum; the argument forcing an untouched universal vertex no longer follows.
