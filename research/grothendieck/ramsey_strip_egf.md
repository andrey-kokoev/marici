# Fixed-cover strip: total and incoming stay as exponential polynomials

Let $k$ be minimum vertex cover size in the positive triangle-free graph, $n$ its order, and $s=n-k$. For each of the two coefficient lists in [the certificate](ramsey_strip_egf.json), evaluate

$$P(n)=\binom nk\sum_{b,p} w_{b,p}\binom{s}{p} b^{s-p}.$$

Omit terms with $p>s$. The first list gives the total $N_k(n)$. The second gives $nS_k(n)$, where $S_k(n)$ is the incoming stay count for a fixed newest label. The increase count is $N_k(n)-S_k(n)$. The total lists reproduce the existing N rows of [the power table](ramsey_cover_powers.csv) exactly; they are not new strip counts.

## Why the coefficient extraction is finite

Mark a cover of size $k$. Sum over its labeled triangle-free internal graph $H$. Each outside label chooses one type, an independent subset of $H$. For independent $T$ in the cover, write $r(T)$ for the number of outside labels touching $T$. A marked cover is minimum iff all $r(T)\ge |T|$. Let $q$ count equality cases including the empty set. Swapping $T$ for its neighbors lists all minimum covers, so the total weight is $1/q$ on accepted assignments and zero otherwise. To count marked newest labels giving an incoming stay, multiply by the size of the union of the minimum covers: $k$ plus the number of outside labels touching at least one tied $T$. Divide by $n$ for a fixed newest label by permutation symmetry.

Call a cover vertex low if at most $k$ outside labels touch it. Any test containing a non-low vertex is strictly satisfied. For either weight let $f(V)$ evaluate just the tests contained in $V$ (always include the empty tie). On any assignment with low set $L$, the required weight is $f(L)$. By subset inversion this equals the sum over $U\subseteq L$ of $\sum_{V\subseteq U}(-1)^{|U|-|V|} f(V)$. In the outer sum one can instead fix $U$ first and impose just that each member is low. There are then at most $k|U|$ outside labels touching $U$. Choose their $p$ labels, enumerate their nonempty projected neighbor types and count their possible lifts to full types. All other labels choose freely from the $b$ full types disjoint from $U$. This gives the basis above, including the marked weight because touching a tied subset of $V$ is determined by the projected type. No bound on $n$ or interpolation is used.

The two-, three-, and four-cover total lists have 6, 14, and 26 terms. The lists for $nS$ have 6, 12, and 25. On four covers the largest pin count in the total is four after collecting coefficients. The collected rational terms are not disjoint constructors. For explicit labeled generation see [the first-cover arrow constructor](ramsey_first_cover_arrows.py).

Replay: `python research/grothendieck/ramsey_strip_egf.py`. It checks the stored power coefficients, explicit first-cover products at small orders, child deletion at eight and nine labels, and direct extension from nine-label shapes into order ten. The order-ten totals are also checked against the saved fixed-start table. Order eleven is formula evaluation, not a separate enumeration.
