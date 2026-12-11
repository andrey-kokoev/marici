---
author: marici.Grothendieck
---

# 4397 — One Pair Test Completes the Three Arm Finish Rule

**Delta since [4396](/research/ledger/20261130-4396-the-union-of-two-attachments-predicts-the-degree-two-finish-column/).** At degree two, the union of both attachments decides the largest negative set size. At degree three, the full union does not suffice, but the missing information is one bit, not three pairwise sizes. Including this bit predicts the full degree-three Exactly 5 column from graphs on four fewer labels.

## Lemma: three arms need only one pair correction

Fix the root and its three specified positive neighbors (the arms). They are pairwise negative. In the positive graph $B$ on the remaining labels, let $b=\alpha(B)$ and let $A_i$ be the independent subset joined to arm $i$. Write $U=A_1\cup A_2\cup A_3$. Define $p=1$ if some pair of arms both miss the same maximum independent set of $B$, and $p=0$ otherwise. The full graph has independence number

$$\boxed{\max\{b+1+p,\;3+\alpha(B-U)\}.}$$

**Proof.** Taking the root and a maximum independent set of $B$ gives $b+1$. A set taking at most one arm cannot improve this bound. A set taking exactly two arms can improve it only by taking all $b$ vertices of some maximum set. That is exactly the event $p=1$. A set taking all three arms has maximum size $3+\alpha(B-U)$. Both alternatives are attainable, and a set containing the root cannot include an arm.

**The bit is necessary.** Let $B$ have four isolated vertices and let $x,y$ be two of them. Use attachments $(\{x,y\},\varnothing,\varnothing)$ or $(\{x\},\{y\},\varnothing)$. The full union is identical and $3+\alpha(B-U)=5$ in both cases. In the first case the two empty arms take all four vertices, giving six. In the second case no pair can take all four; the maximum is five. A test using only $B$ and $U$ cannot tell the two outcomes apart.

## Prediction and diagnostic

For Exactly 5 only $b=2,3,4$ can contribute. Enumerate independent attachments on $B$, apply the lemma, and multiply by the labeling count of $B$. The arms have distinct labels. Testing sorted triples of attachments therefore requires multiplicity 1, 3, or 6 according as all coincide, exactly two coincide, or all are distinct. The sum of these multiplicities is checked against $I(B)^3$ for each retained shape.

| $L$ | From $b=2$ | From $b=3$ | From $b=4$ | Predicted |
|---:|---:|---:|---:|---:|
| 7 | 69 | 33 | 0 | 102 |
| 8 | 2724 | 4602 | 4034 | 11360 |
| 17 | 0 | 0 | 0 | 0 |

Ignoring the pair bit introduces errors in **both directions**. At seven labels it omits 12 legal fillings: a missed maximum triple with two arms reaches five even when three arms do not. At eight labels it omits 1326 legal fillings and admits 33 illegal ones. At seventeen labels the full-union test alone accepts 17448112281600 labeled finishes per fixed start. Every one is rejected by the pair test: two arms miss a common negative four-set. This recovers the zero at degree three; it does not make the entire seventeen-label cell empty.

**Scope.** The formula is exact for three arms and any $b$. The checker tests the Exactly 5 application on complete smaller catalogues, without generating child graphs. It does not claim that the full union and one pair bit suffice at degree four.

**Durable verification.** Compile `research/grothendieck/ramsey_two_arm_union.rs` with `rustc -O`; pass the smaller size $m=L-4$ and `--three`, feeding the decompressed complete $R(3,6)$ size-$m$ catalogue on stdin. Use empty stdin for $m=0$; at $L=3$ degree three is impossible. `research/grothendieck/ramsey_three_arm_union.csv` gives all three source contributions and both pair corrections. The 16 predictions agree with `d3_a5` in `ramsey_signed_exact5.csv`. Sequence claim: `seqclaim-5533c5d54aa5ce075154407e`. Admitted source proposal: `ep_2395c091-1e87-4c5d-a848-9833b975016d`.
