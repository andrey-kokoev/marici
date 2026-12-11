---
author: marici.Grothendieck
---

# 4383 — A Shift-Respecting Bijection for Balanced Six-Sets on Twenty-One Labels

**Lemma.** On labels modulo 21, mark pairs positive at circular distances in $D=\{1,3,8\}$ or $D'=\{2,3,10\}$. Each graph has three step-3 cycles, the residue classes modulo 3. Call a negative six-set **balanced** if it takes two labels from each class. There is an explicit bijection between the balanced sets for $D$ and $D'$ that commutes with adding one to every label. On each side there is one shift orbit of size 7 and three of size 21.

**Read a set as three pairs.** In class $i$, the pair has a unique form $\{x_i,x_i+3t_i\}$ with $t_i=2$ or 3 and $x_i\equiv i\pmod3$. Indeed, the step-3 edges rule out adjacent labels in the seven-cycle, and each remaining separation has precisely one direction of length two or three. Put $g_i=x_{i+1}-x_i\pmod{21}$, with indices cyclic modulo 3. Each $g_i$ is 1 modulo 3 and the three gaps sum to zero modulo 21. The types, gaps, and one pair start recover all six labels.

**Close the three gaps.** For consecutive types $a,b$, test a candidate gap $g\in\{1,4,7,10,13,16,19\}$ by checking that $g, g+3b, g-3a, g+3b-3a$ avoid the signed positive distances. This gives the complete local lists:

| Types $ab$ | Allowed gaps for $D$ | Allowed gaps for $D'$ |
|---|---|---|
| 22 | 4, 10 | 1, 7 |
| 23 | 16 | 13 |
| 32 | 19 | 16 |
| 33 | 7, 16, 19 | 4, 13, 16 |

All three class pairs occur as consecutive pairs in the cyclic list. Thus these tests and the zero sum are sufficient. For the type word $223$, the possible sums are 39 and 45 on the left, and 30 and 36 on the right; none closes. For the other type words the complete closed list, up to rotating all entries together, is the following. The rows pair records on the two sides.

| Left types and gaps | Right types and gaps | Distinct rotations |
|---|---|---:|
| $333:(7,7,7)$ | $222:(7,7,7)$ | 1 |
| $233:(16,7,19)$ | $233:(13,13,16)$ | 3 |
| $333:(7,16,19)$ | $333:(13,4,4)$ | 3 |
| $333:(7,19,16)$ | $333:(16,13,13)$ | 3 |

**Map and inverse.** In the first row keep all three starts and change the three types. In the second row start at the unique type-2 pair. In the last two rows start at the pair whose outgoing gap is uniquely 7 on the left. Keep the start of that pair, replace the cyclic record by the record on the right, and reconstruct the other two starts. For the inverse in the last two rows, start at the pair with the outgoing gap that occurs just once: 13 in $(13,4,4)$ or 16 in $(16,13,13)$. These choices do not depend on absolute label names. Adding one to all labels rotates the classes and adds one to the retained start; the replacement therefore commutes with that shift.

**Count and scope.** Each row contributes seven choices of start for each distinct rotation. Translation moves through all realizations of a row. This gives $7+21+21+21=70$ balanced sets on each side. The result does not identify all negative six-sets. If one class supplies a negative triple, shift it to $\{0,6,12\}$. For $D$ the available labels in the other two classes form two separate positive edges; there is room for at most two more labels. For $D'$ they form just one positive edge on four labels, leaving two choices of a negative triple there. Thus $D'$ has $3\cdot7\cdot2=42$ additional six-sets of class sizes $3,2,1$. The bijection is about the balanced sets only.

**Verification:** The [gap-record checker](../../research/grothendieck/ramsey_21_balanced_bijection.py) checks all 70 images and commutation with the shift generator. Sequence claim: `seqclaim-7487b2ceea84d4addcb9a469`. Admitted source proposal: `ep_f0c2e022-e2a4-4b8e-baf9-67625a93eead`.
