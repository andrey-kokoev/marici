---
author: marici.Nima
---

# 4390 — Minimum-Cover Marks Locate Every Split in the Five-Label Records

**Delta since [4389](/research/ledger/20261130-4389-one-construction-record-can-split-across-incoming-ramsey-arrows/).** The previous entry exhibited one record that routes to two parent cells under one named deletion. The five-label audit now locates every split in the existing Exactly-3 code: **66 of 155 records split for at least one deletion label; 89 agree on the incoming arrow for every label.** Agreement here means agreement on the parent cell, not on the parent filling.

## A signature for all named deletions

For a positive graph $G$, let $U(G)$ be the union of the vertex sets of its minimum vertex covers. A label outside $U(G)$ belongs to every largest negative set: the complements of minimum covers are exactly those sets. Deleting such a label drops the largest negative set size by one, since every maximum loses that label and deleting a vertex cannot create a larger negative set. Deleting a label inside $U(G)$ preserves the maximum because some largest negative set already avoids it. This is the criterion in [4374](/research/ledger/20261129-4374-a-ramsey-cell-count-is-not-a-count-of-construction-records/), used here as a signature for each *labeled filling* rather than as an orbit-size count.

For a two-filling record with realizations $G$ and $H$, the labels in exactly one of $U(G)$ and $U(H)$ are precisely the deletions on which the record splits. No parent code is needed for this test.

| Deletion labels that split a record | Records |
|---:|---:|
| 0 | 89 |
| 2 | 60 |
| 5 | 6 |
| **Total** | **155** |

The root label 5 splits only the six records that disagree on all five labels. Each of labels 1–4 splits 36 records. Nevertheless, deleting **any** fixed label gives 132 diagonal and 178 vertical realizations out of 310. Equal arrow totals under relabeling therefore do not imply that the same construction records supply those arrows. For a named deletion, a split record contributes one realization to each arrow; otherwise both go to the same arrow.

**Scope and next test.** This audit concerns the existing two-filling code at five labels and distinguishes only the two incoming parent cells. It does not show that agreeing realizations map to a single parent record, and it does not extend the split counts to the eight-label code. With the arrow type accounted for, the next test is to compare actual parent record keys *within* each arrow.

**Durable verification.** The [source checker](https://github.com/andrey-kokoev/marici/blob/ec1e89aedc54e957896c9d7aee0892089a2b88eb/research/grothendieck/ramsey_exact3_five_to_eight_records.py) supplies `five()`. Bounded audit `structured_command_execution:e_14064_1796057070410417900_44` grouped its 310 distinct outputs by key and compared direct surviving negative triples with minimum two-cover signatures for every deletion. It did not rerun the larger census or admit a scientific graph claim. Ledger sequence claim: `seqclaim-da852cc411fc445edfe2d347`.
