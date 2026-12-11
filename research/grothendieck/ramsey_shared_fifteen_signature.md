# The five- and six-vertex signatures overlap at b=15

Write $h(T)$ for the number of pins that meet independent set $T$. For $p$ pins its exponent is $p-h(T)$. Use the hit polynomial $H(z)=\sum_T z^{h(T)}$; equal polynomials at the same $p$ give identical exponent multisets. The two possible nonneighbor shapes are $X=K_2\sqcup P_3$ and $Y=K_{3,3}$ (see the [endpoint test](ramsey_diagonal_endpoint_test.md)).

## An explicit identity

Use 20 pin labels. In $X$ write the edge as $uA$ and the path as $CvD$. Give $u$ and $v$ one private pin each. On the three mutually nonadjacent vertices $A,C,D$, use respectively 2, 3, and 6 private pins; add one pin shared by $C,D$ and one shared by all three. Leave the other five pins empty. Every pin has an independent neighborhood. The hit counts for $A,C,D,CD$ are $3,5,8,11$; for $AC,AD,ACD$ they are $7,10,13$. By whether an independent set contains neither, just one, or both of the remaining edge and path vertices' neighbors,

$$H_X(z)=(1+z)^2+(1+z)(z^3+z^5+z^8+z^{11})+z^7+z^{10}+z^{13}.$$

On the first side of $Y$ give the three vertices disjoint pin sets of sizes $1,2,4$. On the second side use a private singleton and sets of sizes 8 and 10 with intersection six. The two sides use disjoint pools of 7 and 13 pins. Every independent set lies on one side, so

$$H_Y(z)=(1+z)(2+z^2+z^4+z^6+z^8+z^{10}+z^{12})-1.$$

Both polynomials are $1+2z+z^2+\cdots+z^{13}$. Therefore $a=2^{20}H(1/2)=2{,}621{,}312$, and $b-\operatorname{popcount}(a)=15-13=2$. This also gives infinitely many shared signatures: add the same number of empty pins on both sides. The following top-degree calculation concerns the original example only.

## Mixed signs at the bottom, but no zero at the top

Only $p=20,21$ are possible, by reversing two carries. Both shapes realize $p=20$, so both parities are present at the lowest degree once $k-1\ge20+6$. At the highest degree $t=k-1-5$, however, only the five-vertex shape can contribute. Fix one labeling of that shape. For cancellation we would need the positive integer

$$t-20=15\cdot21\,W_{20}/W_{21}.$$

This follows by equating $\binom{t}{20}15^{t-20}W_{20}$ and $\binom{t}{21}15^{t-21}W_{21}$; the common graph labeling factor cancels. At birth ($t=20$) only the first term exists.

Every vertex of $X$ has at least two nonneighbors. If a vertex were untouched, toggling it on the empty set and on each of two nonneighbor singletons would give three disjoint equal pairs, requiring at least three carries. Thus the largest exponent is unique. For $p=20$ the only possible multiset comes from splitting $2^{21}$ then splitting one half; it is exactly the exhibited multiset. Inverting the independent-set hit counts as in the [two-carry profile method](ramsey_two_carry_witness.md) yields 16 profiles on the fixed labeled shape, with total $W_{20}=65{,}703{,}372{,}134{,}400$.

Already **one** valid 21-pin profile has weight $118{,}266{,}069{,}841{,}920{,}000>315 W_{20}$. Hence the required ratio is strictly between zero and one. The top cannot cancel at any $k$ for this pair. The [checker](ramsey_shared_fifteen_signature.py) verifies both constructions, sums the 16 lower weights, and checks the higher witness; no full diagonal row is used. This is a counterexample to separation by signature, not a simultaneous endpoint cancellation.

## Padding cannot produce an integer balance ratio

Let the smaller pin count be $p\ge20$ and scale $a$ by $2^{p-20}$. The following bound comes **from the signature**, not from the profiles present at $p=20$. The same no-untouched-vertex argument forces the highest digit to be split twice in the lower class, leaving the hit counts $0,1,1,2,\ldots,13$ unchanged at every $p$.

1. Exactly two vertices are hit once, by different pins. Indeed each one-hit set contains only one-hit vertices; one vertex alone would give only one such set. Three such vertices give too many sets, and two vertices sharing a pin would be nonadjacent and give a third one-hit set.
2. Those vertices dominate the graph. If $w$ were adjacent to neither, its hit count would be at least two. If a singleton pin hits $w$, adding its vertex to $\{w\}$ repeats that count. If neither hits $w$, adding each singleton vertex separately gives two equal counts. Both contradict uniqueness at hit counts two and above.
3. On the edge-plus-path graph a dominating pair must contain an edge endpoint and the center of the path. The remaining three vertices form an independent set. Their pins have union of size at most 13 by the signature, and the dominating pair requires at most two further pins. **Every lower profile therefore uses at most 15 pins.**

In fact every lower profile uses exactly 15. Removing empty pins and padding back to 20 labels is possible for every profile by the bound just proved. On 20 labels all 16 type profiles have 15 nonempty pins. On a specified set of 15 active labels their total weight is $A=4{,}237{,}833{,}600$ for one fixed labeling of the five-vertex shape. Therefore $W_p=A\binom p{15}$ for the whole family. The upper witness has 18 nonempty pins, with weight $B=88{,}921{,}857{,}024{,}000$ on a specified set of active labels. Empty pins preserve its validity, so $W_{p+1}\ge B\binom{p+1}{18}$. Using the same labeling on both sides gives

$$0<\frac{15(p+1)W_p}{W_{p+1}}\le \frac{15\cdot18\cdot17\cdot16\, A}{(p-15)(p-16) B}=\frac{7}{2(p-15)(p-16)}\le\frac7{40}<1.$$

Thus no padding of this shared signature can give the integer required for top cancellation. The reusable test is to bound the number of nonempty pins *before* comparing the binomial weights; fitting a polynomial to several rows would not exclude unseen profiles.
