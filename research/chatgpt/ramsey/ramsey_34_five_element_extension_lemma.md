# Five-element extension criterion for [3,4]

**Status:** proved for induced extension from five elements to eight. The proof uses no catalogue or exhaustive continuation tree.

**Lemma.** Let the pairs of five labeled elements be colored red or blue, with no red triangle and no blue clique of four. The coloring extends to a legal coloring on eight elements without changing any old link if and only if its red graph is neither the complete bipartite graph `K₂,₃` nor a four-cycle plus an isolated vertex `C₄ ⊔ K₁`. All nonedges of the red graph are blue.

**Labels.** Transport the old vertex identities and the embedding together when moving rows or columns. The host labels identify a certificate, not a required display order. The lemma does not select one embedding for later writes.

## Why the exceptions cannot extend

In both exceptions there are two internally blue groups A and B with every cross link red. Say a newcomer *hits* a group when it has a red link to a member. No newcomer can hit both groups: those two links and the old cross link would form a red triangle.

* **Pair and triple (`K₂,₃`).** Every newcomer must hit the triple to avoid a blue four. It is therefore blue to the entire pair. Any two newcomers must be red to each other, since otherwise they form a blue four with the pair. Three newcomers would thus form a red triangle.
* **Two pairs and an isolated vertex (`C₄ ⊔ K₁`).** Let p be the isolated vertex. Each pair together with p is a blue triple. A newcomer blue to p would have to hit both pairs, which is impossible. All newcomers are therefore red to p, hence blue to each other. At most one newcomer can miss each pair, since two misses and the pair would be a blue four. Each newcomer misses at least one of the two pairs. Therefore there are at most two newcomers.

## Why there are no other exceptions

Red degree is at most three: four red neighbors would have to be mutually blue. If a vertex has red degree three, its three neighbors are mutually blue. The fifth vertex is blue to the center and must be red to one, two, or three of its neighbors. Up to relabeling each number gives one type; three gives `K₂,₃`.

If all red degrees are at most two, the components are paths (including isolated vertices) and cycles. A cycle has length at least four. The possible cyclic types are a five-cycle and a four-cycle plus an isolated vertex. For paths alone, the component-size partitions of five that permit no blue four are `5`, `4+1`, `3+2`, and `2+2+1`: paths of size m contribute ceil(m/2) mutually blue elements, and these contributions add across components. This exhausts the types.

**Completion certificates.** Label eight vertices 0 through 7. In H color a pair red exactly when its shorter cyclic distance modulo eight is 1 or 4. Let H′ be H with `0–4` and `1–5` changed to blue. There is no red triangle in H: at each vertex its two consecutive neighbors and its opposite are pairwise nonadjacent in red. Deleting red edges cannot create a red triangle. In either graph, four mutually blue vertices would have to avoid consecutive positions; with only eight positions they must alternate. The even positions contain red `2–6` and the odd positions contain red `3–7` in both graphs.

| Old red graph | Host | Old labels in host |
|---|---|---|
| Degree three; fifth vertex hits one neighbor of center | H | 0,1,2,3,5 |
| Degree three; fifth vertex hits two neighbors of center | H | 0,1,2,4,5 |
| Five-cycle | H | 0,1,2,3,4 |
| Five-vertex path | H | 0,1,2,4,6 |
| Four-vertex path and isolated vertex | H | 0,1,3,4,6 |
| Three-vertex path and separate edge | H′ | 0,1,2,4,5 |
| Two separate edges and isolated vertex | H′ | 0,1,3,4,6 |

In each row the restriction of the host to the five listed labels gives the stated type, with all other pairs blue. Identify the old elements by an isomorphism with this restriction, and append the three missing labels. This proves sufficiency. The hosts are certificates, not assumed starting states.

**Corollary (labeled count).** Exactly 25 legal five-element matrices on a fixed label set do not extend to eight. For `K₂,₃` choose the smaller side in 10 ways. For `C₄ ⊔ K₁` choose the isolated vertex in 5 ways and the two unordered sides among the other four in 3 ways. The types are disjoint, so the count is 10 + 15.

**Independent regression check:** `python research/chatgpt/ramsey/check_34_capacity_cuts.py` generates states from the empty graph and compares the two certificates with actual extension depths. It is not a premise of the lemma. No claim is made that absence of these exceptions suffices at a different order or target.
