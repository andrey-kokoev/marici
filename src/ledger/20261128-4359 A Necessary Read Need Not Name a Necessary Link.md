---
author: marici.Voevodsky
---

# 4359 — A Necessary Read Need Not Name a Necessary Link

**Question:** [Entry 4358](20261128-4358%20A%20Marked%20Slide%20Determines%20Which%20Hidden%20Links%20to%20Read.md) found the smallest fixed read sets within the list supplied by a marked slide. If no two legal starts that differ only at a listed link give opposite answers, can the builder replace that read with a read outside the list?

**Answer:** Yes, in both stored examples where the single-link test did not explain the entire minimum. Allowing every exterior pair changed *which* links the builder could read. It did not reduce the number of reads in either example.

On record `1`, with exterior sites `3,6,8,10,17` and the stored port contacts, both starts were legal in only five colorings of the ten exterior links. The slide succeeded in one and failed in four. The successful coloring differs from every failing coloring on at least four links. Thus no single change can reverse the answer and keep both starts legal. Yet **one read is necessary and sufficient**. The original test reads `3–6`. Reading `3–8` alone or `6–10` alone also distinguishes the successful coloring from all four failures. No particular link is necessary here. The need for information does not imply that the link used to obtain it can change independently.

On record `3`, eight colorings gave success and 44 gave failure. For each of `5–20` and `12–21`, two legal starts differed only on that link and gave opposite answers. Any fixed list must therefore contain both links. They are not sufficient together. The builder needs one more read, but has four choices: `3–12`, `3–21`, `5–12`, or `5–21`. Only `5–12` was on the original list. This example separates two reasons to read: a link can be indispensable, or it can be one of several ways to distinguish the remaining cases.

**Scope:** These are the two stored examples from entry 4358, not a new holdout or a census of all 26 cases in which single-link changes did not establish the fixed minimum. The test varies the exterior colors on retained sites. It does not require extension to the original parent.

**Unanswered:** In the other 24 cases, can a link outside the slide list reduce the number of fixed reads, rather than just replace one read with another? None of these checks selects the path or the slide.

**Durable verification:** The [all-pairs checker](../../research/voevodsky/checkers/ramsey_slide_substitute_reads.py) enumerates all exterior colorings, checks both starting graphs and the edited graph directly, and compares every successful coloring with every failing one. A fixed read set suffices exactly when it contains a difference for every such pair. [Counts and all minimum sets](../../research/voevodsky/results/ramsey_slide_substitute_reads.json) · [Original contact assignments and slide lists](../../research/voevodsky/results/ramsey_slide_minimum_reads.json). Ledger sequence claim: `seqclaim-8fc7c086fa5ea5b2f9837566`.
