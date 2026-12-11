# An exact formula at arbitrary cost, and an eventual linearity theorem

Let cost be the minimum witness order minus k for a=2^k, with cost infinite if there is no witness. Deletions must be independent; the empty deletion is allowed.

## Coefficient formula (no unknown graph types)

Fix n. Write V=[n], E=binom(V,2), M=|E|. Introduce commuting variables z_e subject to z_e²=z_e, interpreted as indicators of *nonedges*. Set Z_S=prod_{e in binom(S,2)} z_e; empty products are 1. On squarefree monomials define the linear map L_n(z_A)=2^(M-|A|), leaving X,Y as formal variables. Define

    T_n = prod_{U in binom(V,3)} (1 - prod_{e in binom(U,2)} (1-z_e)).

For P=[p] define the ordinary polynomial

    F_{n,p}(X,Y) = L_n( T_n Z_P prod_{S subset V}
                        [1 + (X Y^[S disjoint from P] - 1) Z_S] ).

Brackets in the exponent denote a 0/1 truth value. Let H_n(a,b)=1 if the coefficient of X^a Y^b in sum_{p=0}^n binom(n,p) F_{n,p} is positive, 0 otherwise. Then

    1{cost_k(b)=c} = H_{k+c}(2^k,b) prod_{t=0}^{c-1} (1-H_{k+t}(2^k,b)).

Equivalently take the first nonzero H_n for k<=n<=2^k-1 and subtract k; an empty set of orders means no witness. The upper limit follows from i(G)>=n+1. A cell count at cost c for the fixed first coordinate is the sum of the indicator over 1<=b<=2^k. This is not restricted to the pairs from hard source graphs of some fixed order.

**Proof.** L_n sums a squarefree polynomial over all Boolean assignments without needing a graph catalogue: a monomial with |A| variables is 1 on exactly 2^(M-|A|) assignments. T_n rejects a triangle and Z_P rejects a nonindependent deletion. On a surviving assignment the factor for S is 1 when S is not independent; otherwise it is X, or XY when S avoids P. The product is exactly X^i(G) Y^i(G-P). Relabelling gives the binomial factor for all choices of P. All coefficients after applying L_n count actual labelled witnesses. Cost zero is minimal at k; the product over earlier orders enforces the minimum also for c>0. This is a closed arithmetic formula, not a claim of computational efficiency. Its expanded form can be enormous.

## For every fixed cost, only finitely many odd parts matter

Write b=q*2^j with q odd. At order k+d the density is 2^-d. Removing isolated vertices gives a core H with the same density. Here is an explicit size bound on H independent of k. A matching of size r gives density at most (3/4)^r. Therefore a maximal matching has size at most floor(d log(2)/log(4/3)); its endpoints are a vertex cover C of size s at most twice this bound. Every vertex outside C is independent of the other outside vertices. For A an independent subset of C let h(A) count its distinct outside neighbors. Counting by the selected cover subset gives

    1 = sum_{A independent in C} 2^(-[s-d+h(A)]).

All exponents are nonnegative integers because every summand is <=1. If L powers of 1/2 sum to 1, the largest exponent is at most L-1: at a positive largest exponent, terms of that size occur an even number of times, and merging a pair gives the claim by induction. Here L<=2^s. Apply the exponent bound to each singleton A: every cover vertex has at most 2^s-1-s+d outside neighbors. There are no isolates in H, hence |H|<=s+s(2^s-1-s+d). The empty core for d=0 is allowed. The bound proves finiteness; it is not intended as a search limit in practice.

Suppose such a core has i(H)=2^t and one deletion leaves q*2^e independent sets. Adding isolates to reach 2^k realizes q*2^j exactly when

    j>=e  and  k-j>=t-e.

Indeed k-t isolates must be added and j-e of them retained. Thus every core/deletion contributes a fixed pair of lower bounds. For every cost cap c, take the union of these conditions over d<=c. This explains the two-column exponent rules for cost two; the same form works for every cost cap. It does not assert that the two-cost list of odd parts works at other costs.

**Consequence.** For fixed q and fixed cost cap, the admissible exponents are a finite union of intervals [e,k-(t-e)]. For sufficiently large k these intervals all overlap, giving one interval, or none. Its cardinality is k plus a constant if q occurs. Let Q_c be the finite set of odd parts that occur at some cost <=c for some k. The number of b values of minimum cost exactly c is eventually affine in k, with slope |Q_c|-|Q_{c-1}| (Q_{-1} empty). This follows by subtracting the cost-at-most counts; different odd parts cannot give the same b. The theorem does not determine the cost-three slope or the first k at which it applies.
