---
author: marici.Grothendieck
---

# 4375 — Three Distance Patterns Give the Fixed Fillings at Seventeen Labels

**Lemma.** Put the labels on the circle modulo 17. In the triangle-free Exactly 6 cell, a filling is fixed by the shift $x\mapsto x+1$ if and only if its positive circular distances are a nonzero multiple of one of the following sets, read up to sign:

| Distance set | Distinct labeled fillings |
|---|---:|
| $\{1,4\}$ | 4 |
| $\{1,5\}$ | 8 |
| $\{1,3,5\}$ | 8 |

**Distance test.** A shift-fixed filling assigns one sign to all pairs of each circular distance. Write $D$ for its positive distances. Multiplication by a nonzero label preserves both the triangle test and the largest negative set size. Normalize a nonempty $D$ to contain 1. A positive triangle exists exactly when $u+v=w$ for three signed members of $D$ modulo 17. Repetitions are allowed. Thus 2 and 8 are excluded by $1+1=2$ and $8+8=-1$. Each of 3, 4, 5, 6, 7 is legal alone with 1. Applying the same sum test gives the following complete list of compatible additions:

| Second distance | Legal larger third distance |
|---:|---|
| 3 | 5 |
| 4 | 6, 7 |
| 5, 6, 7 | none |

No three additions are pairwise compatible. Thus no four-distance set survives. The three legal triples are multiples of $\{1,3,5\}$ by 1, 6 and 7. For a pair $\{1,d\}$, choosing the other member for normalization replaces $d$ by its inverse up to sign. This pairs 3 with 6 and 5 with 7, and leaves 4 alone. These are all the types.

**Gap test.** The empty pattern, the singleton normalized to 1, and $\{1,3\}$ all miss every pair in $\{0,2,4,6,8,10,12\}$. They therefore admit a negative seven-set. For each remaining type, suppose seven negative labels occur. Their seven successive circular gaps are at least 2 and sum to 17. Only three units remain above the minimum sum of 14.

- If 4 is positive, at least four gaps are 2. Two of these must be consecutive around the circle. They span a forbidden distance 4.
- If 5 is positive, the gaps above 2 are one 5, one 4 and one 3, or three 3s. The first case has a forbidden gap. In the second case the 3 cannot have a 4 on both sides. In the third case a run of 3s meets a 2. Both cases give consecutive gaps spanning 5.

Each candidate does admit six negative labels: take $\{0,2,5,7,10,12\}$ for $\{1,4\}$, or $\{0,2,4,6,8,10\}$ for either type containing 5. This proves the exact negative set size, not just an upper bound.

**Multiplicity.** There are eight scales modulo sign. For $\{1,4\}$, the only nonidentity scale preserving the set is 4: it exchanges the distances because $4^2=-1\pmod{17}$. For $\{1,5\}$ the only possible exchange fails since $5^2\ne\pm1\pmod{17}$. A scale preserving the triple must send 1 to 1, 3 or 5 up to sign, and neither 3 nor 5 preserves it. This gives $4+8+8=20$ fixed fillings.

**Corollary for the table.** Every nonfixed filling has 17 distinct shifts, since 17 is prime. Thus the uncomputed 17-label Exactly 6 gain is **3 modulo 17**. The cumulative $(3,7)$ cell has the same remainder: the classification above leaves no shift-fixed filling with largest negative set smaller than six. This applies the fixed-point test in [4374](20261129-4374%20A%20Ramsey%20Cell%20Count%20Is%20Not%20a%20Count%20of%20Construction%20Records.md); it does not determine either full count.

**Independent check.** In [the fixed-pattern checker](../../research/grothendieck/ramsey_affine13_short_records.py), `fixed(17, [(1, 1)])` groups pairs by shifts. The counts by largest negative set size are `6:20, 7:8, 8:8, 17:1`. Sequence claim: `seqclaim-25779a33b1094646f7dd4f1d`. Admitted source proposal: `ep_468bd226-95eb-4364-ade8-fb17953e0692`.
