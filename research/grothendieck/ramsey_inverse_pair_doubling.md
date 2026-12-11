# Inverse-pair doubling lemma

Let $G$ be a finite abelian group of odd order, written additively. Mark each unordered pair of distinct members $x,y$ by $[y-x]=\{y-x,x-y\}$. Negation has no fixed nonzero displacement, so there are $(|G|-1)/2$ marks.

**Lemma.** Doubling induces a permutation $\delta([d])=[2d]$. A monochromatic triangle exists if and only if this permutation fixes a mark, equivalently if and only if $G$ contains an element of order three.

**Proof.** Doubling is injective on $G$ because its kernel contains no nonzero element, and hence is bijective by finiteness. It commutes with negation and thus permutes the inverse pairs. On a triangle with common mark $[d]$, orient the first step as $d$. The second step cannot be $-d$, since that would return to the starting member. It is therefore $d$, and the closing link has mark $[2d]$. Equality $[2d]=[d]$ says $2d=d$ or $2d=-d$. Since $d$ is nonzero, this is equivalent to $3d=0$. Conversely $0,d,2d$ are three distinct members with all links marked $[d]$ whenever $d$ has order three.

**Cyclic specialization.** For $G=\mathbb Z/(2c+1)$ the construction has $c$ marks and avoids monochromatic triangles exactly when $3$ does not divide $2c+1$. Modulo nine the fixed mark $[3]$ gives the triangle $0,3,6$. Modulo seventeen doubling has two cycles on marks and no fixed mark: transitivity is not required. This is a test for the specified construction, not an optimality claim.

## Affine moves on inverse-pair marks

**Lemma (descent after forgetting direction).** Let $G$ be a nontrivial finite abelian group of odd order. On displacements use the quotient $q(x)=[x]=\{x,-x\}$, including the singleton $[0]$ (not an edge mark). For an automorphism $A$ of $G$ and $b\in G$, let $F(x)=A(x)+b$. There is a function $\bar F$ with $q\circ F=\bar F\circ q$ if and only if $b=0$.

**Proof.** For $b=0$, set $\bar F([x])=[A(x)]$; changing $x$ to $-x$ does not change this class. Conversely, choose $x\ne0$. If $F$ descends, then $A(x)+b$ and $-A(x)+b$ must be equal or negatives. Equality gives $2A(x)=0$, impossible because $A(x)\ne0$ and $G$ has odd order. Being negatives gives $2b=0$, hence $b=0$.

**Direction test on the five-cycle.** Doubling a displacement descends. Adding one to a displacement does not: $2$ and $-2$ represent the same mark, but $2+1=3$ and $-2+1=-1$ represent different marks modulo five. Translating *both endpoints* is a different operation: $(y+b)-(x+b)=y-x$, so it preserves each mark.
