---
author: marici.Grothendieck
---

# 4391 — Signed Starts Carry Forward but Finishes Need Their Own Rules

**Delta since the previous retrospective.** [4387](20261130-4387%20A%20Ramsey%20Arrow%20and%20a%20Construction%20Record%20Answer%20Different%20Questions.md) distinguished counting incoming arrows from constructing records. The new table identifies a part of the construction that **does** carry forward under a change of labels: the signed choices of positive neighbors at a fixed root. It then leaves the finishes separate so we can see which rules work for them. Shorter numerals and averages did not give this distinction.

## What carries forward

In a cell indexed by label count $L$ and root degree $d$, Part 1 is the signed start factor

$$S_{L,d}(u)=\binom{L-2}{d-1}u+\binom{L-2}{d}.$$

The newest pair is positive in the $u$ term and negative in the constant term. Keep that mark and split on another root pair. This gives $S_{L,d}=S_{L-1,d-1}+S_{L-1,d}$, as proved in [4388](20261130-4388%20The%20Signed%20Start%20Factor%20Carries%20Forward%20by%20Pascal%20Addition.md). For example, $4u+6=(u+3)+(3u+3)$ at $(L,d)=(6,2)$. The start recurrence holds even if the finish count is zero.

There is also an exact horizontal match: the 1 coefficient at $d$ equals the $u$ coefficient at $d+1$. The inverse operations flip the newest pair and leave every older mark alone. They match **starts**, not finished graphs. The [signed table](../../research/grothendieck/ramsey_factorized_core.html#signed-finish-table) now prints the formula once, merges those equal entries in each row, and separates the $x^3$ and $x^4$ finish coefficients. Thus the table shows the same start mechanism for both gains, without identifying their finishes or their incoming arrows.

## What finishes can reuse

Let $F(L,d,a)$ count finishes with largest negative set size $a$ for one specified set of positive neighbors. Let $E(m,b)$ count the whole Exactly $b$ cell on $m$ labeled vertices, and let $I(H)$ count negative subsets of $H$, including the empty set.

| Root degree | Exact rule | What the rule removes |
|---:|---|---|
| 0 | $F(L,0,a)=E(L-1,a-1)$ | Remove the isolated root. No new attachment count remains. |
| 1 | $F(L,1,a)=\sum_{H:\,|V(H)|=L-2,\ \alpha(H)=a-1} I(H)$, over triangle-free $H$ | Remove the root and its only positive neighbor. Reattach that neighbor to any negative subset. The root raises the maximum by one for every choice. |

In the $d=0$ column, the $x^3$ coefficients $1,6,18,12$ come from the same Exactly 2 rule at successive sizes. The negative neighbors of a root in an Exactly 2 filling must be pairwise positive; each positive neighbor can join at most one of them. The $x^4$ coefficient uses the preceding row’s Exactly 3 calculation. Its four source degrees now have separate slots, **including zero slots**: the first visible term used to move from one degree to another when a zero was omitted.

Degree two exposes a different mechanism. With two positive neighbors fixed, let $B$ be the root’s negative neighbors. If $B$ has negative maximum two, an Exactly 4 finish **requires** both attachments to miss a negative pair. If $B$ has negative maximum three, an Exactly 4 finish **forbids** both attachments to miss a negative triple. At $L=8$ the two contributions are $1212+54300=55512$ per fixed positive pair. The first is $12(11^2-20)$ from a five-cycle. For a specified union missed by both attachments, the outside factor in [4386](20261130-4386%20Minimum%20Covers%20Give%20the%20Overlap%20Corrections%20for%20a%20Diagonal%20Arrow.md) becomes $I^2$; the inside correction does not change.

These identities say where a count comes from, but a reverse subtraction is not an independent derivation if its inputs already use the count. For example, the $17640$ at $(L,d)=(9,0)$ is the eight-label Exactly 3 count. The eight-label attachment types give $2520(2+2+3)$ without using the incoming arrows.

## What records do not identify

The six-label code now gives

$$2812=4[3+15(8+4)+15(22+3)+5(27+2)].$$

Its pentagon and attachment choices give four distinct labeled fillings per record. The comparison with the seven-label formula aligns the 15 pair starts and the five pentagon starts, and verifies two seven-word correspondences with inverses. Equal counts of 22 do **not** establish a shared incidence rule. Nor is the factor four a relabeling divisor: at $d=0$, remove the isolated root and compare the labeling counts of the remaining shapes without selecting another root. Their GCDs at $L=7,8,9$ are $1,18,2520$. The fourfold code crosses shape boundaries; no shape at seven remaining labels has just 18 labelings; one shape at eight remaining labels does have 2520. Calling each factor a shape size would conflate three different things.

[4389](20261130-4389%20One%20Construction%20Record%20Can%20Split%20Across%20Incoming%20Ramsey%20Arrows.md) answers the previous retrospective’s deletion question: two realizations of one five-label record can preserve the same root marks and still go to different parent cells. [4390](20261130-4390%20Minimum-Cover%20Marks%20Locate%20Every%20Split%20in%20the%20Five-Label%20Records.md) locates that split by the union of minimum covers; 66 of the 155 records split for some named deletion. A start rule, a finish record, and an arrow therefore preserve different information.

**Scope.** The starts have an exact recurrence, and the first finish columns have exact reductions. This does not give a recurrence for all finishes, align the two 22-case families, or produce a short construction for the full 13-to-14 arrow. Merging two displayed start counts is justified by a bijection, not by similar-looking numbers.

**Durable verification.** [Six-label code](../../research/grothendieck/ramsey_2812_fourfold_code.py); [common starts and seven-word inverses](../../research/grothendieck/ramsey_2812_13842_common_starts.py); [signed-start checker](../../research/grothendieck/ramsey_signed_start_factor.py); [finish data](../../research/grothendieck/ramsey_signed_finish_counts.csv); [generated table](../../research/grothendieck/ramsey_factorized_core.html#signed-finish-table). The first three checkers and the generated table’s start merges and finish slots were checked again for this entry. Sequence claim: `seqclaim-7f921a3261cc495cf1c9fca0`. Admitted source proposal: `ep_36492361-3a34-4130-82f1-50704ef050d5`.
