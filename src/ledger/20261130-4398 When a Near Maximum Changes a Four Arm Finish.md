---
author: marici.Grothendieck
---

# 4398 — When a Near Maximum Changes a Four Arm Finish

**Delta since [4397](/research/ledger/20261130-4397-one-pair-test-completes-the-three-arm-finish-rule/).** For three arms only a *maximum* missed by a pair can beat the root bound. For four arms, three arms can miss a set one short of maximum and still beat that bound. The test below identifies exactly when that changes the answer, not just when such a set exists.

## The residual profile

Keep the root and its four specified positive neighbors fixed. Those neighbors (the arms) are pairwise negative. Let $B$ be the triangle-free positive graph on the other $L-5$ labels, let $b=\alpha(B)$, and let $A_i$ be the independent subset joined to arm $i$. For $j=2,3,4$, put

$$r_j=\max_{|S|=j}\alpha\left(B-\bigcup_{i\in S}A_i\right).$$

**Lemma.** The largest negative set has size $M=\max(b+1,2+r_2,3+r_3,4+r_4)$. The root attains $b+1$ together with a largest negative set in $B$. Without the root, a choice of $j$ arms leaves precisely the indicated residual graph available. For zero or one arm the result cannot exceed $b+1$. This proves the formula. It counts attachments on the smaller graph, with no need to build the finished graph.

## The sharp near-maximum criterion

Keep the pair test, full-union test, and the triple test for an *entire* maximum. Now omit the triple test for a set of size $b-1$. **This omission changes the maximum if and only if**

$$r_3=b-1,\qquad r_2<b,\qquad r_4\le b-3.$$

Indeed $r_3=b$ is already tested. At $r_3\le b-2$, three arms cannot exceed the root bound. At $r_3=b-1$, the triple gives $b+2$. It wins strictly exactly when neither $2+r_2$ nor $4+r_4$ reaches $b+2$, giving the last two inequalities. In that case omitting the test gives $b+1$ instead of $b+2$. For Exactly 5, it therefore loses legal fillings only at $b=3$, and admits illegal ones only at $b=4$.

**First corrections, without a catalogue.** For $b=3$ at $L=8$ or $b=4$ at $L=9$, the source in that class is an edgeless graph on $b$ vertices. The criterion says that three of the arms together use exactly one vertex $x$, at most one arm is empty, and the full union has at least three vertices. Choose $x$ in $b$ ways and the outlying arm in four ways. Of the other three arms either all use $x$ or exactly two use it: four choices. The outlying arm must use at least two of the other $b-1$ vertices and can independently use $x$. It is unique, so there is no overlap. The count is

$$b\cdot4\cdot4\cdot2\sum_{j=2}^{b-1}\binom{b-1}{j}.$$

This gives the first **96 rescues** at eight labels and the first **512 rejections** at nine labels. The latter is not the net correction at nine labels: there are also 11136 rescues from maximum-three sources there.

## Full-column prediction

Enumerate independent attachments on each smaller shape, apply the maximum formula, and multiply by $(L-5)!/|\operatorname{Aut}(B)|$. The checker tests sorted quadruples with their labeled-arm multiplicities; the multiplicities sum to $I(B)^4$ on each retained shape. At eight labels the source contributions for $b=1,2,3,4$ are $0+2862+909+0=3771$. At seventeen labels the surviving $b=4$ contribution is 133641446400. Dropping just the near-maximum test would add 661261708800 false finishes there. At eighteen labels the full prediction is zero.

**Scope.** The maximum and omission tests concern four arms on arbitrary $B$. The census predicts Exactly 5 on the 16 displayed rows. It does not say that every near-maximum witness is decisive, nor that this profile suffices at five arms.

**Durable verification.** Compile `research/grothendieck/ramsey_two_arm_union.rs` with `rustc -O`; pass $m=L-5$ and `--four` with the complete decompressed size-$m$ $R(3,6)$ graph6 catalogue on stdin. At $m=0$ use empty stdin; for $L<5$ four positive neighbors are impossible. `research/grothendieck/ramsey_four_arm_union.csv` gives the source counts and the effect of dropping just the near-maximum test. All predictions match `d4_a5` of `ramsey_signed_exact5.csv`. Sequence claim: `seqclaim-d77e97e9de9f67fe6e83922d`. Admitted source proposal: `ep_0535cf45-ceb8-4320-af70-fc4b476f347f`.
