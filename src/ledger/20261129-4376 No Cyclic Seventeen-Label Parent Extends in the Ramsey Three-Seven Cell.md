---
author: marici.Grothendieck
---

# 4376 — No Cyclic Seventeen-Label Parent Extends in the Ramsey Three-Seven Cell

**Lemma.** Let a filling on 17 labels have no positive triangle and no negative seven-set. If a cycle of length 17 preserves its pair marks, no legal 18-label filling restricts to it. The new pairs need not respect the cycle.

**Starting point.** Number the labels modulo 17 so the cycle adds one. [Entry 4375](20261129-4375%20Three%20Distance%20Patterns%20Give%20the%20Fixed%20Fillings%20at%20Seventeen%20Labels.md) classifies the positive circular distance sets up to multiplication by a nonzero label. They are $\{1,4\}$, $\{1,5\}$ and $\{1,3,5\}$, with 4, 8 and 8 labeled realizations for this shift. A shift-fixed attachment would have to join all or none of the labels. Ruling out those two choices does not prove the lemma. We must rule out every possible attachment.

**Attachment test.** Let $S$ be the positive neighbors of the new label. It must contain no positive pair (triangle test) and meet every negative six-set (seven-set test). These conditions suffice because every new forbidden set would contain the new label. In particular $S$ is nonempty. Translate so that $0\in S$.

**Distance rule.** Let $F$ contain distances forbidden between members of $S$. Start with the parent's positive distances. If $0,d\in S$, all labels in $(\pm F)\cup(d\pm F)$ lie outside $S$. If this union contains a negative six-set, the pair $0,d$ is impossible. Translation and reflection preserve the parent, so we can add $d$ to $F$. A distance added this way restricts the attachment; it does not change a mark in the parent.

1. **Positive distances 1, 3, 5.** The six positive neighbors of 0 lie outside $S$. No pair of them is positive, since that pair would complete a positive triangle with 0. This is already a missed six-set.
2. **Positive distances 1, 4.** If $0,6\in S$, their positive neighbors include $\{1,4,7,10,13,16\}$, a negative six-set. Add 6 to $F$. Now 0 alone excludes $\{\pm1,\pm4,\pm6\}$, another negative six-set.
3. **Positive distances 1, 5.** Use the following witnesses. In each row all six labels lie in $(\pm F)\cup(d\pm F)$ and no pair has circular distance 1 or 5.

| Known forbidden distances used | Distance $d$ to exclude | Negative six-set missed if $0,d\in S$ |
|---|---:|---|
| 1, 5 | 4 | 1, 3, 5, 9, 12, 16 |
| 1, 5 | 8 | 1, 3, 5, 7, 9, 16 |
| 1, 4, 5, 8 | 3 | 1, 5, 7, 9, 11, 15 |

In the first witness, the distances from 0 are 1, 3, 5, 8, 5 and 1. Each is now forbidden. Thus 0 alone excludes this whole witness. This completes the proof for all three types.

**Scope and check.** These particular parents are blocked; the lemma does not say that the 18-label cell is empty or that pair-distance deductions detect every blocked parent. The [independent attachment checker](../../research/grothendieck/ramsey_17_to_18_fixed_parents.py) tries all triangle-safe neighborhoods for each representative: 953, 953 and 545, respectively. Their minimum numbers of missed six-sets are 6, 2 and 6. Sequence claim: `seqclaim-798aa6c8b6e233507ffeff24`. Admitted source proposal: `ep_5a44bb1c-2799-45ee-b426-5ce2bffbd2b0`.
