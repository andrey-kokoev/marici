# Four stays: exact rank of the bipartite shuffle products at every order

Let d=n−4≥5. The bipartite critical target has dimension T(d)=C(d+2,3)−d−3. Take the products of a one- and a three-stay response and the products of two two-stay responses, over Q. **Their span has dimension T(d)−E(d)**, where

* E(2m) = 2 C(m+2,3),
* E(2m+1) = (m+1)(m+2)(2m+3)/6.

Thus E(d) is the exact required **relative** rank of the remaining tests modulo products. It is not a defect of the combined tests. For example at n=18 the product rank is 375 of 543; the established finite certificate implies the nested tests supply the other 168 modulo products there. The calculation below does not use these finite ranks. The previous linear deficit bound for the *combined* tests is unchanged.

## Why products can be counted without a matrix

Write a normalized primitive monomial as its exponent word. Disjoint union is shuffle multiplication. Let A be the rational shuffle algebra of words whose first letter is positive, including the unit. Order the letters with zero greatest. The Lyndon polynomial basis theorem for the rational shuffle algebra (Radford) implies that A is polynomial on all Lyndon words other than the single letter zero. Indeed a mixed Lyndon word starts positive. In the nonincreasing Lyndon factorization of a positive-start word a zero singleton cannot occur: it would have to come first. Conversely shuffle products of the indicated generators start positive. Triangularity of the Lyndon shuffle basis gives the claim, in each finite word length and degree. **An exponent zero is a letter; it is not the empty word.**

Let B_j be the bipartite response space at word length j≤3. Use the [lower-strip results and low-degree ranks](ramsey_four_stay_critical.md). Write L for B₁; it has one generator of every positive degree. At length two, B₂ is all positive-start words except the single missing word (1,0). The decomposable subspace of A at length two is Sym²L and lies in B₂. Choose a homogeneous complement G₂ to Sym²L in B₂. Its classes are independent modulo all decomposables; (1,0) supplies the only other length-two generator needed in A.

Here is the key check at length three. The length-three decomposables of A are the span of Sym³L, L shuffle G₂, and the products (c) shuffle (1,0), c≥1. These summands are independent because A is polynomial and the chosen length-two generators are independent modulo products. In each degree c+1 the last product has a nonzero coefficient at (1,0,c). No element of B₃ can have this coefficient: its first two exponents must sum to at least two. The other two summands lie in B₃, since they are products of known bipartite tests. Hence the intersection of B₃ with **all** decomposables is exactly Sym³L ⊕ (L shuffle G₂). No inaccessible two-stay generator can produce a hidden dependence here. Choose G₃ complementary to this intersection in B₃.

In a graded polynomial algebra, homogeneous elements independent modulo decomposables extend to polynomial generators: complete their linear parts to a basis at each word length, then undo lower-length product terms by triangular substitution. Consequently L, G₂, G₃ generate a free polynomial subalgebra. Its part of word length four is precisely the requested product span. Its four summands correspond to length partitions 1+1+1+1, 1+1+2, 2+2 and 1+3. This proves equality of dimensions, not only an upper bound from counting input pairs.

## Hilbert series and explicit remainder

Let x record the sum of exponents. Write H_k(F) for the Hilbert series of the kth symmetric power of a space of series F. It satisfies k H_k(F)=Σ_{i=1}^k F(x^i)H_{k−i}(F), starting with H₀=1. The known inputs are

    L  = x/(1−x)
    B₂ = x/(1−x)² − x
    B₃ = x/(1−x)³ − L − 2x² − x³.

For B₃, positive-start words number C(d+1,2) in degree d≥1. Remove the word (1,0,d−1); the remaining number is attained for d≥4. At degrees two and three use the actual dimensions zero and four, respectively. These give the last two subtractions.

The generator series and the exact product rank series R are

    G₂ = B₂ − H₂(L)
    G₃ = B₃ − H₃(L) − L G₂
    R  = H₄(L) + H₂(L)G₂ + H₂(G₂) + L G₃.

Substitution and collection of rational functions give

    x/(1−x)⁴ − x/(1−x)² − 3/(1−x) − R
       = x(1+x)²/(1−x²)⁴ − 3 − 4x − 3x² − x³.

The left side in degree d≥5 is T(d)−rank(products). Taking even and odd coefficients on the right gives E above. [Coefficient calculator](ramsey_four_stay_product_rank.py) uses only this symmetric-power arithmetic; no graph generation or rank search.

**Next proof target.** Project the four-center nested responses to the quotient by this polynomial product space and prove rank E(d) there. Distinct Lyndon generators give a way to remove product terms without losing track of overlap. An entry count in the quotient is not yet an independence proof for the nested responses, and failure of these particular responses to span would not prove failure of the history rule.
