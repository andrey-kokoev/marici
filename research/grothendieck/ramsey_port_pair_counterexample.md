# PORT-PAIR-01 is false: regular degree balance does not recover smaller-set obligations

## Question:

Does every impossible regular predecessor assembly have the certificate stated in PORT-PAIR-01?

## Answer:

No. The following symbolic family satisfies its full source conditions. The degree-cover equations force every port multiplicity. Every resulting completion is illegal. Nevertheless, an exact dual witness prevents every certificate of the stated form, even if pair-additivity is removed and the maximum-set weights are arbitrary nonnegative numbers.

No graph generation, independence checker, optimizer, or certificate search was used. All counts and independence claims below follow from the displayed construction.

### 1. Source family

Fix an integer r≥2 and set K=7r. Take seven disjoint independent parts B_0,...,B_6, each of size 2r, with indices modulo seven. Join all points of B_i to all points of B_(i+1), and add no other edges between these parts. Add a set Z of r−1 isolated points. Call the resulting graph H.

Thus H is the independent blow-up of a seven-cycle, with r−1 additional isolated points. It is triangle-free. Its order and edge count are

    h=14r+(r−1)=15r−1,
    e(H)=7(2r)^2=28r^2=K(h−K+1)/2.

An independent set can use at most three cycle parts: occupied parts must be independent in the seven-cycle. Three nonadjacent parts attain 6r points. All isolated points can be added. Hence

    α(H)=6r+(r−1)=7r−1=K−1.

All source conditions of PORT-PAIR-01 hold.

### 2. There are exactly seven permitted port neighborhoods

An independent triple of positions on the seven-cycle has cyclic gaps 2,2,3. Thus its seven possible forms are {i,i+2,i+4}.

To attain α(H), a set must contain all of Z and all points of three such parts. Therefore the entire family F of independent (K−1)-sets is

    T_i=Z union B_i union B_(i+2) union B_(i+4),  i=0,...,6.

Since r≥2, Z is nonempty. Every two members of F intersect. The disjointness matrix D on F is the zero matrix.

### 3. Exact degree balance forces the port multiplicities

Let m_i be the number of installed arms with neighborhood T_i. A point of B_j has degree 4r in H. It belongs to T_j, T_(j−2), and T_(j−4). Its degree-cover equation is

    m_j+m_(j−2)+m_(j−4)=K−4r=3r.

Subtract the equation at j−2 from the equation at j. This gives

    m_j=m_(j−6)=m_(j+1).

All seven multiplicities are equal, so each equals r. Their total is 7r=K. Every point of Z then has K contacts, as required by its zero degree in H.

Thus a degree-balanced assembly exists, and its port multiplicities are unique. The full graph is triangle-free and K-regular: each arm has K−1 core neighbors and the root; each cycle-core point has 4r+3r neighbors; each isolated-core point and the root has K neighbors.

### 4. Every balanced assembly is illegal

Take the independent core set

    I=B_0 union B_2 union B_4.

It has 6r points. Its points meet neither T_1 nor T_6. All r arms of each of these two types can therefore be added to I. The resulting independent set has size

    6r+r+r=8r>K=7r.

Because the multiplicities are forced, this excludes EVERY regular completion of the declared core. It is not only a failed choice of ports.

The full candidate has 22r points. The argument does not claim that 22r is a global Ramsey threshold.

### 5. No certificate of the stated form exists

For any nonnegative maximum-set weights z_I, disjointness contributes nothing because D=0. Thus, for any signed degree prices a_x,

    w(T)=sum_(x in T) a_x.

Sum w over the K installed ports with the forced multiplicities. Exact degree balance gives

    K min_T w(T)
      ≤ sum_i r w(T_i)
      = sum_x a_x (K−deg_H(x))
      ≤ sum_I z_I + sum_x a_x (K−deg_H(x)).

This contradicts the strict inequality required by PORT-PAIR-01. The argument permits arbitrary nonnegative z; it is stronger than excluding only pair-additive z.

The explicit moment-dual witness is particularly simple:

    λ(T_i)=1/7 for all seven types,
    η(I)=1 for all I in F.

For a cycle-core point, K(Vλ)_x=7r·3/7=3r=K−4r. For an isolated-core point, K(Vλ)_x=K. Since D=0, the equation

    P^T(KDλ+η)=P^T 1

holds for every incidence matrix P. Hence increasing the coefficient order while retaining the same maximum-set witness family cannot repair this failure.

### 6. Small explicit member

Take r=2:

| Quantity | Value |
|---|---:|
| Allowance K | 14 |
| Cycle-part sizes | 4 each |
| Isolated core points | 1 |
| Core order h | 29 |
| Core edges | 112 |
| Core independence | 13 |
| Permitted port types | 7 |
| Forced multiplicity per type | 2 |
| Full candidate order | 44 |
| Full candidate degree | 14 |
| Explicit forbidden independent set | 16 points |

This one core refutes PORT-PAIR-01. The family gives the same failure for every r≥2.

### 7. Why the certificate loses the obstruction

Every maximum core independent set includes Z. Every permitted port also includes Z. Thus every maximum-set witness meets every port, and the entire disjointness test becomes empty of information.

The illegal set uses a smaller core independent set which omits Z. It then gains arms that the maximum core sets cannot use. Exact degree balance does not remove this effect.

This realizes a smaller-core-set failure inside the precise regular source domain. It is not an example of a smaller inclusion-maximal set in H: adjoining Z to I makes it a maximum core set and blocks all arms. In fact, every inclusion-maximal independent set of this H is maximum, since every independent pair of cycle positions extends to an independent triple.

The lost condition is Hall's inequality on SUBSETS of a maximum group. Here I has 6r points but meets only 5r arms. Its enlargement I union Z meets all 7r arms and passes the single union-size test. Actual matchability of that maximum group would still fail, because a matching must also satisfy Hall's inequality on I. Thus retaining exact matching states, or the prior simultaneous-extension formula with residual intersections and all new-vertex subsets, detects the obstruction. Maximum-group union-size tests alone do not.

## Unanswered:

What source-derived certificate can retain the smaller-core-set obligations and still give a universal strict bound? This refutation does not settle that question, and it does not refute ROOT-MIX-07. The failed PORT-PAIR-01 statement is not repaired here by banning isolated core points, imposing an extremal-order condition, or adding new witness constraints. Each such change would need a new claim.
