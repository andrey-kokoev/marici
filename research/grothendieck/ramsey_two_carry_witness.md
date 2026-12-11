# Two carries: the top degree can vanish without an untouched vertex

Consider the diagonal pair $(a,b)=(2622,9)$. There are seven ones in $2622=2^{11}+2^9+2^5+2^4+2^3+2^2+2$, so the carry count is two. At cover size $k=30$, the top coefficient is zero even though **every top-degree realization in both pin classes hits every free root nonneighbor**. The adjacent degree survives. This answers the existence question; no claim of global minimality or of a theorem for all two-carry pairs is made.

## Counting profiles without a cover table

Let $B$ be the graph on the free root nonneighbors, and $p$ the number of free root neighbors (pins). For each independent $T$ of $B$, let $g(T)$ count the pins not joined to $T$. Then $i(B)=b$, $\sum_T2^{g(T)}=a$ and $g(\varnothing)=p$. Start with the binary digits of $a$, split two digits successively into equal halves, and assign the resulting exponents to the independent sets. Only assignments decreasing weakly under set inclusion are possible. The counts of each pin type are then **determined**, not guessed. For each independent $S$, inclusion-exclusion gives

$$\#\{\text{pins joined to every vertex of }S\}=\sum_{T\subseteq S}(-1)^{|T|}g(T).$$

Subtract counts for strict supersets in descending order to recover the exact-type counts $c_S$. Reject negative counts. Otherwise the assignment is realizable: assign each of the $p$ labeled pins one independent type with the required multiplicity. Its weight is the number of labelings of $B$ times $p!/\prod c_S!$. This inversion works for any number of carries; only the digit-splitting step changes.

Nine independent sets need at least four vertices. On four vertices the candidates for $B$ with nine independent sets are a star and two disjoint edges. The [exact checker](ramsey_two_carry_witness.py) finds no profile on the star. For one fixed labeled copy of the two-edge shape the counts are:

| Pins $p$ | Type profiles | Weight $W_p$, including the three shape labelings | Profiles with an untouched vertex |
|---:|---:|---:|---:|
| 10 | 8 | 302,400 | 0 |
| 11 | 16 | 1,995,840 | 0 |

Put $t=k-1-4=25$. At this highest degree, the absolute contributions from the two classes are proportional to $\binom{t}{p}9^{t-p}W_p$. They have opposite signs. They are equal because $t-10=9\cdot11 W_{10}/W_{11}=15$. Thus the coefficient vanishes in the full diagonal sum, not just after restricting to some of its shapes or profiles.

## Why degree 24 survives in this example

On five vertices even the empty set, singletons and nonedges alone give at least $1+5+(10-6)=10$ independent sets by Mantel's bound. Thus at degree 24 exactly one nonneighbor is excluded. If it attaches to $D$ in $B$, its choices of attachments to the free pins number $2^{g(D)}$. Each remaining pin has $q=9+i(B-D)$ choices; on the two-edge shape $q\in\{13,15,18\}$. Let $M_p(q)$ be the profile-weighted mean of $\sum_{D:\,9+i(B-D)=q}2^{g(D)}$ in class $p$.

| $q$ | $M_{10}(q)$ | $M_{11}(q)$ |
|---:|---:|---:|
| 13 | 534 | 142 |
| 15 | 1,064 | 432 |
| 18 | 1,024 | 2,048 |

At the adjacent degree the class-weight ratio is $\binom{24}{11}W_{11}/(\binom{24}{10}W_{10})=42/5$. For every displayed $q$, $q M_{10}(q)>(42/5) M_{11}(q)$. The ten-pin contribution therefore wins in each group. Its sign is negative (one excluded nonneighbor and fourteen excluded pins). The three groups cannot cancel each other. No untouched vertex and no full $C_{30}$ calculation are needed for this check.
