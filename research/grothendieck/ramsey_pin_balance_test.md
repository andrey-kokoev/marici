# Exact integer balance on a pin-padding family

A family starts at a specified lower pin count $p_0$ and first base $a_0$. Each new empty pin replaces $a$ by $2a$, without changing $b$. We test **all** lower and upper profiles of the resulting pair, not just extensions of the exhibited profiles. For two carries the possible pin counts are $p$ and $p+1$ in the families below. At the highest degree $t$ on a minimum nonneighbor shape, cancellation requires $t-p=R(p)=b(p+1)W_p/W_{p+1}$ to be a positive integer. If both classes occur this condition is also sufficient, at that specific degree. A top cancellation alone is not a missing diagonal pair.

## No cutoff on extra pins

Start with the binary digits of $a_0$ and reverse both carries in every way. In these tests $4$ divides $a_0$, so increasing all exponents does not unlock another sequence of two binary splits. Subtract each assigned exponent from its class's pin count to obtain the multiset of hits. Then assign it to the independent sets of the minimum-order nonneighbor graph, with zero hits on the empty set. Take **all** its minimum-order shapes, weighted by labeling multiplicity.

The calculation never introduces a total pin budget during inversion. For each nonempty independent $S$, inclusion-exclusion on hits gives the number of pins whose type contains $S$. Subtraction over strict supersets determines each nonempty type multiplicity $m_S$. Reject negative values. Otherwise these pins realize the hit counts; all remaining pins have empty type. Completeness also follows from the bound $j\le\sum_v h(\{v\})$ on the number $j$ of active pins. This is a consequence of the signature and the finite shape, not an assumption that all profiles already fit at $p_0$.

Group the results by $j=\sum m_S$. Add $j!/\prod m_S!$ to the coefficient for that group, with the shape's labeling factor. The lower and upper weights are thus binomial polynomials in $p$ and $p+1$. In particular a profile too large to fit in the first row is retained. Profile recovery works by assigning exponents to tests, not by enumerating finished graphs or pin rows; it can still be expensive for larger signatures.

## Arithmetic certificate

Reduce $R=P/Q$ to coprime polynomials with integer coefficients. If the reduced denominator is constant, the answer is the congruence $P(p)\equiv0\pmod Q$ on the positive-weight domain. Otherwise the checker constructs and verifies an integer-polynomial Bézout identity $AP+BQ=D>0$; at a hit, $Q(p)$ divides $D$. It does not factor $D$. For an efficient tail certificate write $P/Q=S+U/Q$ by rational polynomial division. Let $L$ clear denominators of $S$. Once $0<|U/Q|<1/L$, the quotient cannot be an integer, since $S(p)$ lies on the $1/L$ lattice. The checker certifies the signs of $U,Q+LU,Q-LU$ for the whole tail by forward differences, and tests the finite prefix exactly. This terminates because $U\ne0$ and $\deg U<\deg Q$. If there is a prefix where a pin class is absent, there is no balance on that prefix.

## Results

Here a shared signature means identical hits from two distinct source shapes. For $b=15$ these have different orders; for the $b=9$ test they have the same order.

| Family $(b,a_0,p_0)$ | Shared lower hit multiset | Positive integer balances $(p,R)$ on the full family |
|---|---|---|
| $(15,2621312,20)$ | $0,1,1,2,\ldots,13$ | none |
| $(15,5240704,21)$ | $0,1,1,2,\ldots,9,11,12,13,14$ | none |
| $(9,1276,9)$ | $0,1,1,2,\ldots,7$ | none |
| $(4,20,3)$, positive control | — | $(3,18),(4,8),(5,5)$ |

The first two rows use the edge-plus-path at the highest degree. Their signatures also fit $K_{3,3}$, as checked separately. The $b=9$ row uses **both** four-vertex shapes with nine independent sets, the star and two disjoint edges. At $p=9$ the upper class is absent. At $p=10$ even the *whole* upper class cannot prove a bound below one: $R=1296/443>1$ but it is not an integer. At every $p\ge11$, $0<R<1$. Thus this test handles a shared case for which the previous simple growth argument is insufficient. It does not establish that all $b=15$ signatures have been tested.

The control gives $R(p)=12p/((p-1)(p-2))$. It produces actual top cancellations, not merely nonintegral ratios: the three cover sizes are respectively $k=24,15,13$. There are no others for $p\ge3$ in this family.

**Replay.** `python research/grothendieck/ramsey_pin_balance_test.py` compiles the [active-profile solver](ramsey_pin_signature_cores.rs) with checked arithmetic, checks signature sharing, tests the integer ratios, and compares them with direct binomial evaluation. Requires Python and `rustc`. No coefficient CSV or saved cover count is an input.
