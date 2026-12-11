# Conditional strict dominance of a blue cross-link for [3,k]

**Status:** proved for the partial state specified below. A legal coloring has no red triangle and no blue clique of size k. An extension preserves all links already written.

## Lemma

Let k ≥ 4. The **whole current state** consists of disjoint sets A and B of size k−2 each, and one vertex p. All links within A and within B are blue. All links from p are blue. Every link between A and B is red except uv, where u is in A and v is in B. **The link uv is the only blank.**

Both colors are legal for uv. Red permits at most two additional vertices. Blue permits at least three. Hence blue strictly dominates red for maximum reachable order from this state.

## Proof

Either write leaves the old red graph bipartite with p isolated. A blue clique within one side together with p has size at most k−1. A blue clique meeting both sides can use only u, v and p, and then only if uv is blue. Its size is at most three, less than k. Thus both writes are legal.

**Upper bound for red.** Say a newcomer hits a side if it has a red neighbor there. No newcomer can hit both sides: the two red neighbors would be joined by red. A newcomer blue to p would have to hit both sides, since otherwise it joins p and a whole blue side to form a blue k-clique. Thus all newcomers are red to p and consequently blue to one another. Every newcomer misses at least one side. At most one newcomer can miss each side, since two that miss it form a blue k-clique with it. There are only two sides, so there are at most two newcomers.

**Construction for blue.** Add three mutually blue vertices x, y, z. Their complete lists of red neighbors among the old vertices are:

| Vertex | Old red neighbors |
|---|---|
| x | u and v |
| y | p and all of A |
| z | p and all of B |

Every listed neighborhood is internally blue. Thus no red triangle is introduced. For a blue clique containing x alone among the newcomers, its old members lie in {p} and at most one of A without u and B without v. Hence it has at most k−2 old members. For y alone or z alone, the old members lie in the opposite side, also of size k−2. With x and y, the old members lie in B without v, of size k−3; with x and z the argument is symmetric. With y and z no old vertex can join. The three newcomers alone have size three. All these cliques have size less than k.

**Exchange.** Given any legal red-branch extension by t vertices, t ≤ 2. Keep all links fixed before the decision, write uv blue, and use the first t vertices of the blue construction. This matches its size, and the third newcomer gives a strictly larger legal extension than any on the red branch. The colors involving future vertices need not be the same on the two branches.

## Paired-exchange corollary

For k ≥ 4, draw an edge for each link in the class forbidden on a triangle. The completed witness in the proof contains two distinct partial states to which the lemma applies. To see them, place z with A and y with B. The resulting sides each have size k−1. The graph is a complete bipartite graph on these sides with two disjoint edges subdivided once: the edge uv is replaced by the path u–x–v, and the edge zy by z–p–y.

**Proof.** Select either subdivided pair. Remove its intermediate vertex and both endpoints of the other pair. Leave the selected link unset. Removing one endpoint from each side leaves k−2 vertices on each side. The intermediate vertex of the other pair remains and is isolated because both its neighbors were removed. Within each side there are no edges. Across the sides every link is an edge except the selected link, the only blank. These are exactly the premises of the lemma, for either selection.

Thus the same strict exchange applies at uv in one partial state and at zy in the other. This does not give two independent writes in one state.

## Vertex identity

The blank is the pair {u,v}. Keep that pair and the two groups when moving rows or columns. In the corollary, keep the selected subdivided pair. Do not select a different pair because it is now first in the display.

## Scope and check

This rule neither generates its input state nor selects uv at an earlier prefix with other blanks. It does not claim a global Ramsey endpoint. At k=4 its bounds are total order at most seven on red and at least eight on blue.

[Regression checker](check_pending_cross_link_exchange.py): `python research/chatgpt/ramsey/check_pending_cross_link_exchange.py`. The checker tests the blue construction for k=4 through 10. The symbolic argument, not those finite tests, proves the lemma for every k ≥ 4.
