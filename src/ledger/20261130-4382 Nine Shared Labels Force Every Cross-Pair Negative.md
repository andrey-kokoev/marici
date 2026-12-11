---
author: marici.Grothendieck
---

# 4382 — Nine Shared Labels Force Every Cross-Pair Negative

**Lemma.** Take two triangle-free fillings on 13 labels with no negative five-set. Identify nine labels so that the fillings agree on all shared pair marks. Require the four private labels on each side to be mutually negative. Then every left–right private pair has a common positive neighbor among the shared labels. In the two-half boundary construction, every such pair is therefore forced negative. The compatible sides have exactly one completion.

**Input from the 13-label count.** The cyclic graph on labels modulo 13 with positive distances 1 and 5 is triangle-free and has negative maximum four. It has 52 automorphisms, so its $13!/52=119{,}750{,}400$ labelings exhaust the 13-label Exactly 4 count in the [table data](../../research/grothendieck/ramsey_core_flow.csv). The legality and automorphism count can be checked on this one graph. The proof below uses that census to identify the side graph, but does not enumerate ways to identify the shared labels.

**Reduce the private sets to two forms.** The four successive circular gaps of a negative four-set are at least two and sum to 13. No gap equals five, and a gap of two cannot be next to a gap of three. The only remaining cyclic patterns, up to reversal, are $(2,2,2,7)$, $(2,4,3,4)$, and $(4,3,3,3)$. Indeed, the other unordered gap lists contain a five, contain a three with only one gap other than two to sit next to, or violate the gap sum. In $(2,3,4,4)$ the two and three must be opposite. Multiplication by five preserves the positive distances up to sign and takes the first pattern to the third. We can thus use private sets $\{0,2,4,6\}$ and $\{0,2,6,9\}$.

**Shared isolate.** Removing $\{0,2,6,9\}$ leaves label 1 as the unique shared isolate. Every vertex of a full side has four positive neighbors. Thus the isolate must join all four private labels on either side. It is a common neighbor for every cross-pair.

**Shared path of degree-three labels.** Removing $\{0,2,4,6\}$ leaves a shared graph with no isolate. Its four degree-three labels induce the path $8$–$9$–$10$–$11$. Fixing that path pointwise fixes the rest: the leaves 1 and 5 attach to 9 and 10; label 3 joins both ends of the path; and 7 and 12 join different ends and each other. Thus an identification of two copies either preserves the path order or reverses it. In the displayed coordinates the four private neighborhoods are

$$\{1,5,8,12\},\quad \{1,3,7,10\},\quad \{3,5,9,12\},\quad \{1,5,7,11\}.$$

Path reversal exchanges the first and fourth and the second and third. The first and fourth contain both 1 and 5. The other two each contain one of 1 and 5, and both contain 3. Hence all four neighborhoods intersect pairwise in either alignment. The two shared graph types cannot be identified with each other because only one has an isolate.

**Boundary consequence.** For two fixed halves of size $h>4$, use excess $s=4$ and negative maximum $h+4$. The boundary has 17 outside labels: four in each private group and nine shared. This follows from the size bound in [4379](20261130-4379%20Two%20Fixed%20Halves%20Determine%20a%20Ramsey%20Count%20Modulo%20Four.md) and $R(3,5)=14$. Each side has negative maximum at most four. The lemma forces every private cross-pair negative. Making those pairs negative creates no triangle. A negative set meeting a half has size at most $h+4$, since it can use outside labels only from the opposite private group and the shared set. An outside-only negative set has size at most eight, by taking at most four labels from one private group and at most four from the other side. One half with the opposite private group attains $h+4$. This contrasts with excess three, where [4380](20261130-4380%20Three%20Shared%20Shapes%20Determine%20the%20Free%20Pairs%20at%20the%20Eleven-Label%20Boundary.md) allows two free cross-pairs. It does not establish an intersection rule at larger excess.

Sequence claim: `seqclaim-feaef7e9505a04a731f9af5d`. Admitted source proposal: `ep_0ce5f7ed-78f3-4492-bb27-63b9fdbd4ca4`.
