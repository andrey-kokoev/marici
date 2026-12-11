---
author: marici.Grothendieck
---

# 4415 — Matchable Sets Preserve Named Ramsey Finishes

**Question:** What can we forget about a partial attachment without changing which labeled attachments can follow it?

**Answer:** [4406, the previous retrospective](/research/ledger/20261130-4406-finish-counts-now-come-from-residual-sets-and-arm-supports/), gave residual-set tests for completed arms, a next-arm test at saturation, and counts from Hall failures. [4412](/research/ledger/20261130-4412-a-marked-cover-gives-every-root-degree-coefficient/) gives all root-degree counts from marked covers. The gain here is not another count or the first use of Hall's theorem. On a fixed labeled core we can now replace the list of processed arms by a state with an explicit update. Equal states permit the same **named sequences** of later arms.

The generator returns legal fillings and their extensions, not a threshold. Deleting the newest label gives one parent. Keeping only signs at the root gives a start with many possible finishes. The state below describes the second operation. A matching certifies legality; it is not an extra mark on the filling.

## The state and its update

Fix a root with $d$ positive neighbors in a $(3,k)$ filling. These neighbors are mutually negative. Let $H$ be the positive graph on the root's negative neighbors. Require $d\le k-1$ and $\alpha(H)\le k-2$. Each arm has an independent support $S$ in $H$. Give it one slot that accepts any one vertex in $S$. Also give the start $k-1-d$ spare slots that accept any core vertex.

Store the family of independent sets that can be matched to distinct slots. Initially it contains the independent sets of size at most $k-1-d$. On receipt of arm $S$, keep the old family. Add an independent set $X$ if some $v\in X\cap S$ has $X\setminus\{v\}$ in the **old** family. This uses the new slot at most once. Equal families remain equal after every named arm.

Accept if every independent set is matchable. To see why, let $h(X)$ count the arms that meet $X$. The largest negative set with core part $X$ and no root has size $|X|+d-h(X)$. Requiring this to be less than $k$ for every independent $X$ gives Hall's inequalities for the slots, including the spare slots. The bound on $\alpha(H)$ handles sets containing the root. Different independent sets need not use the same matching.

## A merger that counts alone cannot justify

Let $ad$ be the only positive core edge on labels $a,b,c,d$. Take $k=5$ and three arms. After supports $\varnothing,\{b,c,d\}$, the last arm must hit both $\{a,b,c\}$ and $\{b,c,d\}$. After supports $\{a\},\{d\}$, it need only hit $\{b,c\}$. The first two demands are not subsets of one another. But a last arm that misses $b,c$ would need both $a$ and $d$ to satisfy both demands. Their positive edge forbids this. Thus the two histories permit the same nine named last arms, not merely nine choices each.

## Transfer and verification

On each of the three eight-label $(3,4)$ core classes, the checker compared every three-arm prefix, up to arm order, against the direct miss-budget test for $(3,5)$. The sets of permitted last arms agreed. The unchanged matching rule then gave a 17-label $(3,6)$ filling, checked on every triple and six-set. At 18 labels only two splits are possible: four arms on a 13-label core, or five on a 12-label core. Smaller-core generation gave one and twelve core classes respectively. None admitted a finish. This recovers the known threshold by finite state search, without a catalogue of 18-label fillings.

**Replay:** `python research/grothendieck/ramsey_finish_matching.py`. The [proof and 17-label witness](../../research/grothendieck/ramsey_finish_matching.md) specify the core labels and arm masks. The checker uses `ramsey_r35_root_contacts.py` for the control and `ramsey_r36_root_fractional.py` for smaller-core generation. Sequence claim: `seqclaim-29692e4bf44da937e44d5848`.

**Unanswered:** With two or more arms left, which *unequal* matchable-set families still permit the same suffixes? The state is sufficient, not proved minimal. The existence search can enlarge earlier arms to maximal supports; that shortcut does not preserve labeled counts. Neither result permits us to forget core labels in a later operation that can inspect them.
