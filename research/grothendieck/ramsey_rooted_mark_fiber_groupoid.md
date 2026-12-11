# Rooted mark fibers: common formulation for specifications and proofs

Fix a carrier V, a mark function m on unordered pairs of distinct members, and G = Aut(V,m), with marks preserved individually. For a root x and a mark a put F(x,a) = {y != x : m(x,y)=a}. The primary object is the family of action groupoids G_x acting on F(x,a), where G_x is the stabilizer of x. Objects are destinations y; an arrow y -> z is a particular p in G_x with p(y)=z. Retain the permutation, not just its existence. Identity and composition are those of permutations. Transport by g in G sends (x,a,y,p) to (gx,a,gy,gpg^{-1}). Do not identify unrelated root orbits or treat a mark swap as a mark-preserving transport.

**Hehner reading (before/after).** For inputs x,a,y with y in F(x,a), let Keep(y,y') mean y' in F(x,a). Let Move(y,y',p') mean p' is an arrow y -> y' in the fiber. Hide the output p' to obtain CanMove(y,y') = exists p'. Move(y,y',p'). CanMove implies Keep. On a nonempty fiber the converse for all y,y' holds iff the action is transitive. This compares permitted changes of destination, not the number of implementing arrows.

**Gentzen reading (evidence).** From a named arrow derive target membership by applying mark preservation to (x,y) and substituting p(x)=x. Existential-left gives the same conclusion from CanMove. For the reverse sequent, equal marks supply membership only. Existential-right requires a move for the given endpoints. A witness generator is a section of the endpoint map on the requested pairs. If choices must commute with root transport, require s(gx,a,gy,gz)=g s(x,a,y,z) g^{-1}; nonemptiness alone does not supply such a choice.

## Equivariant representative lemma

Let a group $G$ act on addresses $E$ and on a finite set of classes $C$. Suppose $q:E\to C$ is onto and $q(ge)=gq(e)$. A representative selector is a section: $q(s(c))=c$.

**Lemma (standard).** A selector satisfying $s(gc)=g s(c)$ exists if and only if, for one class $c$ per orbit in $C$, some address in $q^{-1}(c)$ is fixed by every member of the stabilizer $G_c$.

**Proof.** For $h\in G_c$, any such section gives $h s(c)=s(hc)=s(c)$. Conversely, choose a stabilizer-fixed address $e$ over each orbit representative $c$, and put $s(gc)=ge$. If $gc=g'c$, then $g'^{-1}g$ fixes $c$ and hence fixes $e$, so $ge=g'e$. This defines an equivariant section on each orbit.

**Pentagon control.** Take addresses to be unordered pairs and classes to be their marks. A one-step rotation fixes each mark but no pair. Neither fiber admits a symmetry-respecting choice of one pair. In contrast, taking the whole fiber always respects transport: $g(q^{-1}(c))=q^{-1}(gc)$, by equivariance and the inverse move. This concerns selection of an address given only its mark, not selection of a move given both endpoints.

**Finite controls.** On the five-header carrier each nonempty fiber has two destinations and the two-element root stabilizer acts freely and transitively. Thus there is one arrow for each ordered pair within a fiber. On the eight-header carrier, at x=+1, the mark-1 fiber consists of the singleton orbit {-4} and the orbit {-2,+2}. There are zero arrows -4 -> +2 and two arrows -4 -> -4. [Orbit checker](checkers/ramsey_rooted_mark_orbits.py). These are symmetries of the marked pair carrier, not necessarily of its directed result table.
