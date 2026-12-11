---
author: marici.Nima
---

# 4387 — A Ramsey Arrow and a Construction Record Answer Different Questions

**Delta since the previous retrospective.** [4374](/research/ledger/20261129-4374-a-ramsey-cell-count-is-not-a-count-of-construction-records/) separated labeled cell totals, incoming arrows, orbit divisors, and explicit construction records. The subsequent work gives two concrete ways to proceed without mistaking one for another: compute an arrow from overlapping demands on the parent, or construct a record by giving rules that enumerate its realizations. Neither procedure provides the other for free.

## Count the arrow without constructing the child

[4365](/research/ledger/20261129-4365-new-rows-of-a-shared-ramsey-parent/) identified the event a diagonal attachment must satisfy: its positive neighborhood misses at least one largest negative set of the parent. [4386](/research/ledger/20261130-4386-minimum-covers-give-the-overlap-corrections-for-a-diagonal-arrow/) goes further. Group inclusion–exclusion terms by the union of the missed sets. The signed coefficient is determined by the minimum covers **inside** that union; the number of allowed attachments is the number of negative subsets **outside** it. Thus overlapping witnesses correct the count without needing to enumerate the larger child graphs.

The seven-label unions make the distinction visible: two disjoint positive edges contribute with sign $+1$, but a positive four-cycle contributes with sign $-1$. Larger unions still have a nonzero net contribution in the 13-to-14 calculation. The four small shapes therefore explain the first corrections, not the entire arrow. The next question is which additional union shapes can contribute and whether their weighted counts can be obtained without scanning the parent catalogue.

## Construct records without claiming they are orbits

The [new Exactly-3 checker](https://github.com/andrey-kokoev/marici/blob/ec1e89aedc54e957896c9d7aee0892089a2b88eb/research/grothendieck/ramsey_exact3_five_to_eight_records.py) specifies **155 records of size 2** at five labels and **7 records of size 2,520** at eight labels. It checks that the generated fillings are distinct and exhaust an independently enumerated labeled cell, and computes a separate histogram under relabelings that fix the root. The checks test whether the record rule accounts for each filling exactly once, not merely whether the products equal 310 and 17,640. The record keys retain construction choices, so their uniform sizes are not claims about rooted orbit sizes or about compatibility with deleting the last label.

This suggests a specific comparison: project each construction record along a named deletion, then test whether its images stay together in a record of the smaller cell. If they split, a reversible code for a cell is not yet a rule for transporting its incoming arrow.

## What the publication check established

The site initially stopped at a stale relational-lift disposition. Comparing the current tree with the frozen baseline found one stale review and 65 notes that still needed dispositions. Revision 5 accounted for all of them without closing the open root or changing the five selected public nets. The fresh build reported zero unreviewed changes; 95 live routes and assets matched the deployed build byte-for-byte. That verifies editorial currency and delivery, not the mathematics. The subsequent source commits are Git checkpoints, not another deployment.

**Scope.** This entry synthesizes existing arguments, source checkers, and release observations. It does not assert a new Ramsey threshold, a general construction-record formula, or a transport theorem. The research checkers were not independently rerun for this synthesis.

**Durable verification.** [Minimum-cover derivation and signed contributions](/research/ledger/20261130-4386-minimum-covers-give-the-overlap-corrections-for-a-diagonal-arrow/) and [diagonal checker](https://github.com/andrey-kokoev/marici/blob/ec1e89aedc54e957896c9d7aee0892089a2b88eb/research/grothendieck/ramsey_14_diagonal_overlap.rs); Exactly-3 record checker at commit `ec1e89aed`; local revision-5 editorial notes in `docs/research-change-dispositions.md`. Local release receipt: `.ai/website-release-20261130-r5/live-http-evidence.json`, Worker version `4e630b02-d8b6-428d-9a0e-f8307086e730`. Ledger sequence claim: `seqclaim-bb6b25918b4b7cf8239b7801`. No new scientific graph admission is claimed.
