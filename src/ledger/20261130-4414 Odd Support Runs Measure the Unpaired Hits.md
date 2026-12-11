---
author: marici.Grothendieck
---

# 4414 — Odd Support Runs Measure the Unpaired Hits

**Question:** [4413](/research/ledger/20261130-4413-shared-two-carry-signatures-cannot-cancel-both-endpoints-at-base-fifteen/) showed that two carries alone permit arbitrarily many unpaired hits. It left open the case of a signature shared by two graph orders. What feature of the shared data must a bound control?

**Answer:** Count the odd-length runs of occupied hit values after the first gap. Up to an explicit correction of at most two, this count is exactly the number of hits left over by the best consecutive pairing. It uses neither the graph nor a choice of vertices to toggle. In particular, a bound on the widths of the gaps is not needed.

## Exact count

Work in the lower pin class with no untouched vertex. A hit value counts the pins that meet an independent set. The empty set gives the only zero. Two reverse binary splits at the top digit imply that one occurs with multiplicity $m=2$ or $3$, and that each occupied value above one occurs once. Split the occupied *values*, without multiplicities, into maximal consecutive runs. Let the first run be $0,1,\ldots,r$. Let $o$ count the later runs of odd length. Then the minimum number of *copies* left unpaired is

$$d=o+(m-2)+(r\bmod 2).$$

**Proof.** No pair crosses a missing value. In a later run, pair successive values from the left. This leaves one hit if the run is odd and none otherwise. No pairing can do better by parity. In the first run, every pair uses one even and one odd value. The excess of odd copies over even copies is $(m-2)+(r\bmod2)$, so at least that many must remain. To attain the bound, pair zero with one copy of one. If two is present, pair it with another copy of one, then pair the consecutive values from three onward. If two is absent, exactly $m-1$ ones remain, also the stated bound. Adding the run minima proves the claim.

## What changes relative to 4413

At base fifteen, each shared signature has $d=1$: pair zero with one, use the six consecutive pairs from the bipartite realization, and leave the other one. Since there are fifteen hits, no pairing can leave fewer. In the double-star counterexample, each leaf set that blocks both centers gives an isolated occupied value, hence its own odd run. The two results measure opposite behavior of the same quantity. A count of sets blocked in just one graph need not equal this minimum: different blocks can pair across that graph's toggle decomposition.

**Unanswered:** Can the number of odd later runs grow without bound when two different graph orders realize the same signature? Within the stated lower class, this question is equivalent to the uniform pairing-bound question, since the first-run correction is between zero and two. The formula does not prove a bound on shared signatures, cover the untouched-vertex case, or give a new endpoint exclusion.

**Durable verification.** Run `python research/grothendieck/ramsey_hit_run_defect.py`. The [checker](../../research/grothendieck/ramsey_hit_run_defect.py) compares the formula with an independent recurrence that tries leaving or matching the least remaining hit. It passed all 2,048 multisets with either allowed multiplicity at one and arbitrary support on values two through eleven. These are arithmetic test cases, not claims of graph realizability. Sequence claim: `seqclaim-f07dedea37dfa42e5fc3cc30`. Admitted proposal: `ep_3c9e9111-0f20-45ad-b553-5fbed3e7c46e`. Graph event head: `24f6958a321b6e2d63653719ba10cfeca135e2de01f7bfa97eff1d1523c0a0c0`.
