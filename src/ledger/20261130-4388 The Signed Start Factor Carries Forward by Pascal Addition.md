---
author: marici.Grothendieck
---

# 4388 — The Signed Start Factor Carries Forward by Pascal Addition

**Signed-start lemma.** Fix a root and a distinguished newest label among $L\ge2$ named labels. A start specifies which $d$ labels have a positive pair to the root. Give a start weight $u$ if the distinguished pair is positive, and weight 1 if it is negative. Let $S_{L,d}(u)$ be the sum of these weights, or **part 1** of the rooted cell. Then

$$
S_{L,d}(u)=S_{L-1,d-1}(u)+S_{L-1,d}(u)\quad(L\ge3).
$$

The initial row is $S_{2,0}=1$, $S_{2,1}=u$. Entries outside the row are zero. The closed form is

$$
S_{L,d}(u)=\binom{L-2}{d-1}u+\binom{L-2}{d}.
$$

**Proof.** Keep the distinguished pair marked and split on an ordinary pair to the root. If the ordinary pair is positive, deleting its label reduces the number of positive neighbors from $d$ to $d-1$. If it is negative, the count stays $d$. The inverse restores the deleted label with the specified sign. Neither case changes the distinguished pair or its weight. For the closed form, select $d-1$ other positive neighbors when the distinguished pair is positive, and $d$ when it is negative.

**Example in the table.** Use coordinates $(L,d,\text{part})$. Then

$$
(6,2,1)=(5,1,1)+(5,2,1)=(u+3)+(3u+3)=4u+6.
$$

At six labels and root degree two, the combined $(3,4)$ and $(3,5)$ gain cell is $(4u+6)(150x^3+96x^4)$. The power of $x$ records the largest negative set size. Both gains use the same start factor; only the finishes differ.

**Why the factor separates.** Once a set of positive neighbors is fixed, a finish assigns all remaining pair marks. For each largest negative set size, any two choices of the same number of positive neighbors have the same number of finishes: a permutation fixing the root carries one neighbor set to the other and preserves legality. This permutation need not fix the distinguished label. The tag stays attached to the start; the statement about finishes is an equality of counts. This gives the signed product of part 1 with **part 2**, the distribution of finishes by largest negative set size.

**Scope.** Pascal addition carries forward part 1, not part 2 or the full cell. The proof deletes an ordinary label while retaining the distinguished pair. It is not a count of legal children obtained by deleting the newest label from a finished graph. In particular it does not compute the incoming arrows discussed in [4387](20261130-4387%20A%20Ramsey%20Arrow%20and%20a%20Construction%20Record%20Answer%20Different%20Questions.md).

**Verification.** The [signed-start checker](../../research/grothendieck/ramsey_signed_start_factor.py) counts all starts through $L=14$ and checks the six-label example for every choice of the root's positive pair. Sequence claim: `seqclaim-985bd4142823ccae99f29180`. Admitted source proposal: `ep_1730fec8-386c-4449-94c8-808a53311962`.
