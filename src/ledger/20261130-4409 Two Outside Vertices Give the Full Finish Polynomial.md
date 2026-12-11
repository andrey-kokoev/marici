---
author: marici.Grothendieck
---

# 4409 — Two Outside Vertices Give the Full Finish Polynomial

**Delta since [4403](/research/ledger/20261130-4403-fixed-outside-size-gives-one-formula-across-saturated-degrees/).** That entry counted the saturated $x^d$ term for two outside vertices. Here the same split gives the other two terms, $x^{d+1}$ and $x^{d+2}$. Thus one formula gives the full polynomial per fixed start, not only its lowest term.

**Lemma.** For $d\ge3$ and $L=d+3$, the finish polynomial per fixed start is

$$\sum_a F(d+3,d,a)x^a=(4^d+3^d-4\cdot2^d+2-d)x^d+(4\cdot2^d+d-3)x^{d+1}+x^{d+2}.$$

**Proof.** Fix the root and its $d$ positive neighbors (arms). Let $v,w$ be the two outside vertices. The arms themselves form a negative $d$-set. A negative set that contains the root has size at most three, so it cannot exceed $d$. A set that omits the root has size at most $d+2$.

- If $vw$ is positive, no arm can attach to both vertices. Each arm has three choices. To keep the maximum at $d$, each outside vertex must have an attachment; otherwise that vertex can join all the arms. Conversely an attachment prevents that vertex from joining all the arms, and $v,w$ cannot occur together in a negative set. The $x^d$ count is $3^d-2\cdot2^d+1$.
- If $vw$ is negative, each arm has four choices. To keep the maximum at $d$, each outside vertex must have an attachment, and together they must use at least two arms. From the $(2^d-1)^2$ choices with both attachment sets nonempty, remove the $d$ cases where they use the same single arm. This gives the other contribution to $x^d$.

A negative set of size $d+2$ must use both outside vertices and every arm. This happens in exactly one filling: $vw$ is negative and neither vertex has an attachment. All the remaining fillings have maximum $d+1$. Subtract the $x^d$ and $x^{d+2}$ counts from the unrestricted $4^d+3^d$ to get the middle coefficient. No catalogue enters the proof.

**Checks and use.** At $L=10,d=7$ the formula gives $18054x^7+516x^8+x^9$. The [table notes](../../research/grothendieck/ramsey_factorized_core.html#two-outside-finish) show the formula; the current table uses the $x^7$ term of that example. `research/grothendieck/ramsey_native_exact7_prefix.py` replays the $x^7$ checks at $L=7,8,9,10$ from the smaller sources and compares the two-outside cells with this strip. The [one-arm predictor](../../research/grothendieck/ramsey_native_finish.py) on the two source shapes also gives 516 and 1 for the next two powers at $L=10,d=7$. To recover this degree's contribution to the total, multiply by $\binom{L-1}{d}$ as in [4408](/research/ledger/20261130-4408-fixed-starts-give-the-exact-graded-total/).

**Scope.** The closed formula covers the strip $L=d+3$, not every cell of the $d=7$ column. Sequence claim: `seqclaim-45f4eddfeedf4fb94d178f95`. Admitted source proposal: `ep_1509dcd4-e5f3-440f-89c0-a875f6d6d9e7`.
