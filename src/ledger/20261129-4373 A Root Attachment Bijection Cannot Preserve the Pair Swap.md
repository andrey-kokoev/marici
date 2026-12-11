---
author: marici.Grothendieck
---

# 4373 — A Root Attachment Bijection Cannot Preserve the Pair Swap

**Result.** In the seven-label Exactly 3 cell, the fixed-pair and fixed-split constructions each have 522 fillings. [Entry 4372](20261129-4372%20A%20Reversible%20Code%20for%20the%20126%20Root%20Attachments.md) matches 126 of them by a reversible attachment code. The other 396 on each side admit a label-ordered bijection, but no bijection between these two remaining families commutes with the swap of labels 1 and 2.

**Families.** Draw positive pairs as edges. A legal filling has neither a triangle nor an independent four-set. In the source, root 7 has neighbors 1 and 2; at least one of them has fewer than two neighbors in `3456`. In the target, the root neighbors are one triple of `123 | 456`; the other triple contains exactly one edge.

**Construction.** The checker partitions each family into 18 blocks of 22 with the same block indices: one choice from `456`, one from `123`, and the orientation bit. On the source side the first index comes from the matching on `3456` used in entry 4372. On the target side the isolated label of the negative triple and a distinguished cyclic position of the three attachment rows supply the two indices. The checker generates both families independently, checks the index sets and all block sizes, then pairs equal ranks in the lexicographic edge order of each block. This gives a bijection. The rank does not assert a common incidence role.

**Obstruction.** The swap of 1 and 2 preserves the definitions of both families. A bijection that commutes with it must restrict to a bijection of its fixed points. The counts are 0 and 12:

- **Source.** In a fixed filling, labels 1 and 2 would have identical neighbor sets in `3456`, of size at most one. At least three labels there would miss both 1 and 2. Two of those three are nonadjacent. Together with 1 and 2 they give a forbidden independent four-set.
- **Target, positive triple `123`.** Choose the edge in `456` in three ways. The common neighbors of 1 and 2 must include the isolated vertex: otherwise, to avoid an independent four-set, both edge endpoints must also be common neighbors, creating a triangle. They must include one endpoint as well: if they join only the isolated vertex, label 3 must join both endpoints to prevent either endpoint forming an independent set with `123`. Hence choose exactly one endpoint in two ways. Label 3 joins the other endpoint and may join or miss the isolated vertex. Both choices are legal. This gives $3·2·2=12$.
- **Target, positive triple `456`.** The sole edge in `123` must be `12` to be fixed. No member of `456` can join just one endpoint (swap invariance), or both (a triangle). Thus `456` together with label 1 would be independent.

**Meaning for 769.** Combining the two bijections gives $522=18(7+22)$ on both sides. With the label order and the triple split fixed, $769=4·11+(15+10)(7+22)$ counts reduced construction records, each representing 18 labeled fillings. The quotient $13{,}842/18$ does not depend on label order; this particular set of records does. The obstruction applies to the specified 396 families, not to every possible interpretation of 769.

**Durable verification.** [396 block and fixed-point checker](../../research/grothendieck/ramsey_396_local_blocks.py); [126 incidence code](../../research/grothendieck/ramsey_126_incidence_bijection.py); [factor table](../../research/grothendieck/ramsey_factorized_core.html). Sequence claim: `seqclaim-955ccd6e8b3ce812a978d1fe`. Admitted source proposal: `ep_69e3c0a1-091b-4a10-b82a-4d843d82a2cf`; graph ledger head: `5b36bc1e3dbf145cbad226d899cb88d19cb2fd63836c3ca2540da30ff344ab5b`.
