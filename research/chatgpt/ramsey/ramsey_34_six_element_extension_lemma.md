# Six-element extension criterion for [3,4]

**Lemma.** A legal six-element coloring extends to a legal eight-element coloring with all old links fixed iff its red graph has no induced `K₂,₃`, `C₄ ⊔ K₁`, or `3K₂`. Here legal means triangle-free in red and with no independent four in the red graph. A nonedge is blue.

**Labels.** The root and the two remaining host vertices are graph vertices, not matrix positions. Use the same embedding after a change of display. The tables prove existence. They do not prescribe a first embedding.

**Necessity.** The [five-element lemma](ramsey_34_five_element_extension_lemma.md) excludes the first two patterns (restrict any purported extension to see this). In `3K₂` a newcomer's red neighbors omit an endpoint of each red edge. Those three omitted vertices form a blue triangle and would be blue to the newcomer. Thus not even a seventh element fits.

**Sufficiency.** Assume none of the three obstructions occurs. We give an induced embedding in a legal host on eight vertices. Use labels modulo eight. In H the red distances are 1 and 4 (shorter cyclic distance). Let I delete the red edge 04 from H, and let J delete both 04 and 15. H is triangle-free because the neighbors of each vertex are mutually blue. In each host a blue four must alternate on the cycle, but the even class contains red 26 and the odd class red 37. Thus all three hosts are legal. The tables give six old labels; append the other two. Strings of digits denote sets, not edges, in the host columns.

### Maximum degree at most two

Components are paths or cycles. A four-cycle is excluded since any outside vertex gives the forbidden induced `C₄ ⊔ K₁`. A cycle of length five or six gives the two cyclic cases below. If only paths occur, a path on t vertices contributes ceil(t/2) independent vertices. Their sum cannot exceed three, so all components have even order. The partition 2+2+2 is forbidden. This leaves exactly:

| Red type | Host | Six labels |
|---|---|---|
| path on six | J | 012345 |
| paths on four and two | J | 012457 |
| five-cycle plus isolated vertex | J | 012357 |
| six-cycle | I | 013457 |

### Maximum degree three

No higher degree is possible, since four red neighbors are independent. Choose any vertex v of degree three. Its red neighbors form an independent set A of size three. Name the other two vertices x and y. Set P = N(x) ∩ A and Q = N(y) ∩ A. Swap x,y so |P| ≤ |Q|. The color of xy and the triple (|P|, |Q|, |P ∩ Q|) specify every edge up to relabeling A: v is red precisely to A, and the sizes determine the four membership classes in A.

Each of P,Q is nonempty, since A and a vertex missing A would be an independent four. Neither has size three: such a vertex and v would give an induced `K₂,₃` with A.

* If xy is red, P,Q are disjoint to avoid a triangle. Only sizes (1,1) and (1,2) fit.
* If xy is blue, P ∪ Q has size at least two, or x,y and two missed arms are an independent four. In the (1,1) case the supports are therefore disjoint. In the (1,2) case disjointness would leave x isolated on the four-cycle formed by v,y and the two arms of Q, so the intersection has size one. In the (2,2) case the supports intersect; they cannot coincide, as the two common arms and the three independent vertices v,x,y induce `K₂,₃`. Again the intersection has size one.

| xy | (sizes, intersection) | Host | Six labels | v |
|---|---|---|---|---|
| red | (1,1,0) | H | 012346 | 2 |
| red | (1,2,0) | H | 012345 | 1 |
| blue | (1,1,0) | J | 012346 | 2 |
| blue | (1,2,1) | H | 012356 | 1 |
| blue | (2,2,1) | H | 012456 | 1 |

The degree cases exhaust all legal inputs without the obstructions. The listed restrictions preserve both red edges and blue nonedges, proving sufficiency. The hosts are proof witnesses, not assumed initial states. The independent computational check in `check_34_six_extension.py` is not used by this proof.
