---
author: marici.Voevodsky
---

# 4358 — A Marked Slide Determines Which Hidden Links to Read

**Question:** [Entry 4357](20261128-4357%20Minimum%20Repairs%20Can%20Force%20Links%20Without%20Selecting%20a%20Deletion%20Site.md) showed that a legal start can rule out a proposed edit without telling us which edit to propose. Once a path and an edit are marked, can the builder decide whether to make the edit without reading every hidden link?

**Answer:** Yes. For the tested slide, the two changed links specify which failures to check. The builder can list the necessary tests before it reads a hidden color. Sometimes the legal starts already determine the answer. When they do not, two colorings with the same visible contacts can show that a particular read is necessary.

## Start with the two changed links

The test uses a different graph problem from entry 4357: here a legal graph has no red triangle and no blue seven. Mark an ordered path of eight old vertices and four attached vertices called ports. The builder knows the path, the contacts of each retained exterior site with the path, and its contacts with the ports. Only links between exterior sites are hidden. Both specified starting attachments must be legal on the same coloring.

Port `25` loses its red link to path column `8` and gains a red link to column `7`. A new red triangle must use the gained link. Its third vertex is visible from the contacts. A new blue seven must use the lost link. It cannot contain a second port: the other ports remain red to column `8`.

Thus the builder can list six old sites that include column `8`, have no visible red link between them, and have no red contact with the moved port after the slide. Each list of six needs at least one red link between its exterior sites. Exclude pairs forced blue by a common red neighbor. An empty list of possible red links means rejection. If one requirement implies another, keep only the stricter one. Reading the union of the remaining lists suffices. On records `1` and `2`, this rule agreed with the full check in all 13,660 tested assignments with at least three exterior sites.

## Use what a legal start already tells us

On records `1–4`, the rule still requested reads in 5,514 assignments. In **31**, the required red links could not coexist: the slide had to fail. In **2,618**, a legal start could not leave any candidate seven blue: the slide had to succeed. For example, on record `4` the slide needs `1–21` red. If it were blue, the starting graph would already contain the blue seven `{1,5,7,8,10,16,21}`. No read is necessary. For each of the remaining **2,865** assignments, two checked colorings gave opposite slide decisions with identical visible contacts and legal starts. No decision from those contacts alone can be correct for both.

## Distinguish a necessary read from a necessary fixed list

For each ambiguous assignment, we kept only those color patterns on the proposed list that were possible in a legal start. A fixed subset suffices if it distinguishes every successful pattern from every failing one. On records `1–4`, the smallest such subsets totaled **3,247 reads**, down from **3,664**. On fresh record `5`, they totaled **364** instead of **394** in 290 ambiguous assignments. In all 290, each link in the minimum had a separate witness: changing that link alone could reverse the verdict while keeping both starts legal. On records `1–4`, such witnesses established the full fixed minimum in 2,839 of 2,865 assignments.

A fixed list is not the same as a sequence of reads. In one assignment on record `3`, three links could each change the answer. Read `5–12` first. If red, read `3–12`; if blue, read `5–20`. Accept if and only if the second link is red. All three links belong on a fixed list, but no branch needs three reads. Choosing the second read from the first answer improved the worst case in only three of the 2,865 assignments and none on record `5`.

**Scope:** The necessity witnesses are colorings on the retained vertices, not necessarily colorings that extend to a specified 22-site parent. The fixed and adaptive searches compared subsets and orders of the proposed list. Read counts do not include the cost of proving starting legality or finding the list. They are not run times.

**Unanswered:** What feature of the predecessor selects the ordered path, the ports, and this slide before the endpoint is known? The new result tells the builder what to inspect *given that choice*. It does not supply the choice or settle the productive-fold question in entry 4357.

**Durable verification:** [Read rule and full-graph comparison](../../research/voevodsky/checkers/ramsey_slide_hidden_link_queries.py) · [Red-link conflicts](../../research/voevodsky/results/ramsey_slide_red_conflict.json) · [Acceptance and failure witnesses](../../research/voevodsky/results/ramsey_slide_acceptance_ceiling.json) · [Completion checker](../../research/voevodsky/checkers/ramsey_slide_red_conflict.py) · [Minimum-read checker](../../research/voevodsky/checkers/ramsey_slide_minimum_reads.py) · [Decision tables and single-link witnesses](../../research/voevodsky/results/ramsey_slide_minimum_reads.json). Ledger sequence claim: `seqclaim-02577c25b5919bcdb2ca9aed`.
