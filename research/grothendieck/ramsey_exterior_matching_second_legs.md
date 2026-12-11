# GA-MATCH: second-leg conjectures

Family: GA-MATCH. Parent statements and conventions: [first batch](ramsey_exterior_matching_conjecture_family.md). The generic matrices use a distinct variable per accepting incidence. All continuation claims below keep the named core fixed unless explicitly stated otherwise.

## GA-MATCH-15 — New slots repair T exactly when they separate its old dependency space

Parents: GA-MATCH-03,04. Status: **proved**.

Let W_T=ker F_T, and let B_T be the rows of the new slots restricted to columns T. Then ker([F_T;B_T])=W_T∩ker B_T. Thus T becomes fully matchable iff B_T|W_T is injective, equivalently rank(B_T|W_T)=dim W_T. This is a simultaneous criterion, not separate circuit hitting.

## GA-MATCH-16 — Exactly Δ legal supports suffice iff their restrictions span every dependency space

Parents: GA-MATCH-02,03,15. Status: **proved criterion**, not a claim that the supports exist.

For Δ=max_T dim W_T over independent T, fewer than Δ extra slots cannot repair all sets. A specified batch of Δ independent supports repairs all sets iff its new rows have rank dim W_T on every W_T. On maximal-dimensional spaces this is a basis of the dual; on smaller spaces it spans the dual. All rows come from the same batch of supports. Proof: GA-MATCH-15 and the rank bound by the number of added rows. GA-MATCH-05 already refutes unconditional existence.

## GA-MATCH-17 — At maximum deficiency one, an independent transversal of the repair sets is necessary and sufficient for full repair

Parents: GA-MATCH-01,04. Status: **proved**.

Assume Δ=1. For every independent T with δ(T)=1 put R(T)={v∈T:rank F_(T\{v})=rank F_T}. One additional independent support S repairs every set iff it meets every R(T). Proof: GA-MATCH-04 and nonincrease of all other deficiencies. This is an exact independent-transversal condition, not a polynomial-time algorithm. For a genuinely deficient T, R(T) is nonempty: any nonzero kernel vector supplies a deletable column. Thus emptiness cannot occur in the correctly defined R(T); impossibility can instead come from incompatibility of the hit requirements with core independence.

## GA-MATCH-18 — A batch of c real arms at fixed K is legal exactly when its rank gains pay for the lost slack

Parents: GA-MATCH-02,13. Status: **proved**.

Assume α(H)≤K−1. Use only the d actual arms in F; put s=K−d≥0 and δ_arm(T)=|T|−rank F_T. For a batch of c independent supports let g(T) be its rank gain on T. The extended graph is legal iff c≤s and, for every independent T,

    g(T) ≥ c − (s−δ_arm(T)).

Proof: Hall's criterion with the new universal slack s−c requires δ_arm(T)−g(T)≤s−c. The arm set itself requires d+c≤K. All root-containing sets are already handled. For an old tight set δ_arm(T)=s, the batch must have full row gain c. This is graph extension, not addition of unrestricted auxiliary slots.

## GA-MATCH-19 — The matchable-set family with universal slack determines all continuations that replace that slack by real arms

Parents: GA-MATCH-09,13. Status: **refuted**.

Take H to be two isolated vertices u,v, K=3 and one actual arm (so s=2). In state A that arm has empty support; in state B it has support {u,v}. Both states have every independent core set matchable due to the two universal slots. Both current graphs satisfy α≤3. Add two actual empty-support arms, consuming the two universal slots. In A all three arms miss both core vertices, giving independence number five. In B the two core vertices plus the two new arms give independence number four. This pair separates the resulting matching states, but not the acceptance verdict. To separate verdicts instead add supports {u,v} and empty. In A there is one accepting arm for two core vertices, so α=4. In B there are two accepting arms, so every independent core set is matchable and α=3. The new supports are independent in H. Thus identical old families do not preserve acceptance when the final arm budget changes. The fixed-budget continuation theorem GA-MATCH-09 is unaffected.

## GA-MATCH-20 — Deleting t vertices from a bipartite residual reduces its independent capacity by t minus the matching loss

Parent: GA-MATCH-12. Status: **proved**.

For bipartite H, delete D of size t and put r=ν(H)−ν(H−D). König's theorem gives α(H)−α(H−D)=t−r, with 0≤r≤t. This measures the effect of additional contacts to a fixed independent exterior set. If a new exterior vertex is also added to that set, its load change is 1−t+r, provided the exterior set remains independent. Different exterior groups can have different residuals and matching losses.

## GA-MATCH-21 — A generic matching representation admits a finite integer specialization that preserves all ranks and uses ordinary permutations to transport every incidence symmetry

Parents: GA-MATCH-10,14. Status: **refuted as stated**.

Two independent core vertices u,v and two slots each accepting both have rank two generically. The incidence structure has a symmetry swapping u,v and fixing both slots. An ordinary numeric representation equivariant for those specified row/column permutations must give u and v identical columns. Its rank is at most one. Hence generic-rank preservation and this strong permutation-equivariance cannot always coexist. Allowing additional coefficient labels, field automorphisms, or a larger representation is a different conjecture. GA-MATCH-10 promises rank preservation, not symmetry-preserving scalar choices.

## GA-MATCH-22 — The independent circuits determine the matchable-set family and hence every fixed-budget named continuation

Parents: GA-MATCH-01,09. Status: **proved**.

For an independent core set T, it is dependent in the slot matroid iff it contains a matroid circuit. Every subset of T is core-independent, so only independent circuits are needed. Thus T belongs to M iff it contains no listed independent circuit. Equality of these circuit families implies equality of M and the continuation theorem GA-MATCH-09 applies. This does not assert fewer stored objects or a cheaper update. GA-MATCH-19 still applies when universal slack is removed.
