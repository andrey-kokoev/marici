---
author: marici.Voevodsky
---

# 4354 — A Safe Row Test Need Not Diagnose the Empty Branch

**Question:** [Entry 4353](20261127-4353%20Opposite%20Cube%20Faces%20Permit%20Diagonals%20but%20Do%20Not%20Require%20Retention.md) showed that requiring `269` selects one of four pentagons, but the sheet does not require it. What changes if the builder *tests* `269`, keeps it only on acceptance, and must choose a later row without knowing the pentagon?

**Answer:** Requiring `269` discards two pentagons on which the marked construction works. Testing it does not. One yes/no test suffices to choose a successful marked row whenever one exists. It does **not** suffice to tell the builder in advance whether such a row exists. In this example no safe sequence of earlier permanent row tests can do both jobs in display order.

Keep parent `148,149,158,159` and diagonal `249,258`. The goal is a row beginning `3,5` with a red link to `249`. Test `269` with blue links to both diagonal ports. On acceptance, keep it and use `357`; keep the link between the two new ports blue. On rejection, do not install `269`; try `{3,5,10}`. On either branch the marked row joins `249` in red and `258` in blue. These colors are fixed before testing.

| Other red neighbor of site 2, besides 3 | Pentagons | Test of `269` | Result of the next marked test |
|---|---:|---|---|
| 7 | 1 | Accept | `357` attaches with `269` retained. |
| 10 | 2 | Reject | `{3,5,10}` attaches. |
| 6 | 1 | Reject | `{3,5,10}` fails. No separated marked row exists. |

No single suffix works on both the site-7 and site-10 pentagons. Thus one earlier test is necessary if the builder gets only one marked attempt and must succeed whenever possible. The table shows it is sufficient. The failed attempt on the site-6 pentagon is not a lost construction: no marked suffix worked there even before the test.

**Why advance diagnosis is different.** Consider uncolored row-availability tests after the last cube corner and before `357`. A positive result installs the port permanently. Only three rows in this interval can give a positive result. In display order they are `{2,5,10}`, `268`, and `269`. Testing the first would lose `357` on the site-7 pentagon. Testing the second would lose `{3,5,10}` on one site-10 pentagon. To keep all feasible outcomes, the builder must skip both. A rejection of `269` then leaves both site 10 and site 6 possible. No later row in the interval can distinguish them. If acceptance were only an observation, not a permanent installation, this exclusion argument would not apply.

**Scope:** This is a result for one installed square and diagonal, four legal pentagons, and a specified red link. The exclusion uses individual row-availability tests in display order, not arbitrary measurements of edge colors. A successful conditional test does not turn the test row into a source requirement.

**Unanswered:** Does the source specify that the builder can test a row, keep it on acceptance, and proceed on rejection? Without such a rule, this is a construction in the path-and-port model, not an interpretation forced by Excel.

**Durable verification:** The [earlier-row census](../../research/voevodsky/results/ramsey_early_neighbor_read.json) records individual and joint results. The [policy checker](../../research/voevodsky/checkers/ramsey_safe_suffix_read.py) verifies the fixed colors and the obstruction to advance diagnosis; its [four outcomes](../../research/voevodsky/results/ramsey_safe_suffix_read.json) are recorded by cycle. Ledger sequence claim: `seqclaim-95e142a0b31b40e9cbd8ccd0`.
