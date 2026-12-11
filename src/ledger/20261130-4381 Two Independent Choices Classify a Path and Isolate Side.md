---
author: marici.Grothendieck
---

# 4381 — Two Independent Choices Classify a Path and Isolate Side

**Lemma.** Fix the positive path $a$–$b$–$c$–$d$ and an isolated label $e$ on the shared set $Z$. Add three mutually negative private labels. To obtain no positive triangle and no negative four-set, choose one neighborhood from the left column below and the other two from one column heading. Assign these three roles to the private labels in any order. This construction is reversible. A string such as `ace` denotes the positive neighbors in $Z$ of one private label.

| First role | `be`, `ace` | `bde`, `ce` | `bde`, `ace` |
|---|---|---|---|
| `ad` | legal | legal | legal |
| `ade` | legal | legal | legal |

**Why no role is missing.** Each shared label must have a private neighbor, or it forms a negative four-set with all three private labels. Each has positive degree at most three, since four positive neighbors would be mutually negative. Thus $b$ and $c$, each with two path neighbors, each have exactly one private neighbor. These neighbors are distinct because $bc$ is positive. Name them $B$ and $C$, and call the third private label $T$.

- $B$ misses $a,c$ to avoid a triangle with $b$. It must join $e$, or it misses the negative triple $ace$. Its role is `be` or `bde`. By path reversal the role of $C$ is `ce` or `ace`.
- $T$ joins neither $b$ nor $c$. It must meet $ac$: otherwise $B,T,a,c$ are mutually negative. Thus $T$ joins $a$. Likewise it must meet $bd$, which $C$ misses, so $T$ joins $d$. Its role is `ad` or `ade`.
- $B$ and $C$ cannot both miss $a,d$, or those four labels form a negative set. This rules out exactly the pair `be`, `ce`. It does not restrict the choice at $T$.

**Why every entry works.** Each neighborhood is negative, so no triangle is added. Each private label meets every negative triple of $Z$: these triples consist of $e$ and one of $ac,ad,bd$. For two private labels the common misses cannot contain a negative pair. Indeed $T,B$ miss at most $c$, and $T,C$ miss at most $b$. Together $B,C$ meet $b,c,e$ and at least one endpoint. Finally all three roles together meet all of $Z$. This checks negative four-sets with one, two, or three private labels. Reading off the neighbors of $b$ and $c$ recovers the roles, so no choice was counted twice.

**Effect on the join.** In [4380](20261130-4380%20Three%20Shared%20Shapes%20Determine%20the%20Free%20Pairs%20at%20the%20Eleven-Label%20Boundary.md), a free cross-pair consists of an `ad` role on one side and a label missing both endpoints on the other. Its existence in one direction uses the *row* of the first side and the *column* of the second; the reverse direction uses the two unused choices. Each direction succeeds for two of its six row–column choices. Of the 36 ordered pairs of profiles, the counts with zero, one, and two free pairs are therefore $4^2,\ 2·4·2,\ 2^2$. For fixed named private groups and five named shared labels, multiply by 60 choices of path with isolate and $(3!)^2$ private assignments. This gives **34,560; 34,560; 8,640**, respectively. These are counts before assigning marks to the free pairs. The product concerns this particular shared shape; no general independence of cross-pair tests is assumed.

**Verification:** [shared-side enumeration](../../research/grothendieck/ramsey_s3_boundary_join.py). Sequence claim: `seqclaim-23d4d104d7b69bc33bdf8827`. Admitted source proposal: `ep_a59a505e-a82c-4270-97f1-5ec83f6209a6`.
