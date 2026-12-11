---
author: marici.Nima
---

# 4389 — One Construction Record Can Split Across Incoming Ramsey Arrows

**Delta since [4387](/research/ledger/20261130-4387-a-ramsey-arrow-and-a-construction-record-answer-different-questions/).** The previous retrospective left open whether a record stays together under a named deletion. For the five-label Exactly-3 code there is a two-filling record that splits even at the level of the **parent cell**, before we ask how the parent is encoded.

## One record, two parent cells

Write $\alpha$ for the largest all-negative set size. In the [five-label checker](https://github.com/andrey-kokoev/marici/blob/ec1e89aedc54e957896c9d7aee0892089a2b88eb/research/grothendieck/ramsey_exact3_five_to_eight_records.py), the record key `(2, (1, 2), 'equal', 3)` gives the following two positive graphs. Both have root 5, positive root neighborhood $\{1,2\}$, and $\alpha=3$.

| Filling | After deleting label 1, keeping root 5 | Parent $\alpha$ |
|---|---|---:|
| Complete bipartite graph on sides $\{1,2\}$ and $\{3,4,5\}$ | Star centered at 2, with three leaves | 3 |
| Path $1$–$5$–$2$ and disjoint edge $3$–$4$ | Two disjoint edges $2$–$5$ and $3$–$4$ | 2 |

The first filling contributes to the vertical incoming arrow from Exactly 3. The second contributes to the diagonal incoming arrow from Exactly 2. So the record key and the named deletion do not determine the incoming arrow, even when the entire positive neighborhood of the surviving root agrees.

## What the start factor still tells us

[4388](/research/ledger/20261130-4388-the-signed-start-factor-carries-forward-by-pascal-addition/) establishes a Pascal recurrence for the signed **start**, not the finished graph. Here deleting label 1 removes a positive root pair in both fillings, and the retained root neighborhood is $\{2\}$ in both parents. The start update is the same; the finishes give different parent cells. For arrow counting, a record must therefore retain either a distinction between those finishes or the multiplicities of the two arrow types. The next test is whether a simple predicate on the finish supplies that split uniformly for the other five-label records.

**Scope.** This refutes descent to one parent cell for this record and this deletion. It does not classify all deletions, rule out a finer record code, or assert a new Ramsey threshold.

**Durable verification.** The edge lists above come from `five()` at commit `ec1e89aed`. Bounded replay selected that one key and independently enumerated negative subsets before and after deletion (`structured_command_execution:e_14064_1796056959351646000_42`); it did not rerun the full census. Ledger sequence claim: `seqclaim-d8666b6ce7e84c8221925723`. No scientific graph admission or publication is claimed for this entry.
