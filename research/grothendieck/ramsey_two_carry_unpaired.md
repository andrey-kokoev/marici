# Consecutive hit pairs at two carries

**Question:** Does the two-carry hypothesis bound the number of hits that cannot be put in consecutive pairs?

**Answer:** No. The fraction left over can approach one, even for a tree with two adjacent one-hit vertices. This is true for the best pairing of the hit multiset, not just for a particular toggle rule.

## The toggle rule

Use the lower pin class with no untouched vertex, as in the [two-carry endpoint lemma](ramsey_diagonal_endpoint_test.md). The hit 1 occurs twice or three times, and no hit above 1 repeats. Choose two one-hit vertices, u and v. They dominate the graph. Their pins touch no vertex outside the pair: if the pin on u touches w, then uw is an independent set and w and uw have equal hit counts. If that count is at least two it is forbidden. If it is one, then u,w,uw,v already give four one-hit sets (unless w=v).

Delete u and v. For each independent set S that remains, take all extensions by u and v as one block. For nonempty S at most one of u,v can be added, by domination. If one can be added, the two hits are h(S) and h(S)+1. If neither can be added, the single hit h(S) remains. Thus the unpaired nonempty blocks correspond **exactly** to the independent sets that meet both open neighborhoods, not necessarily at different vertices.

For the empty block the result depends only on the pair. If u and v are adjacent, its hits are 0,1,1; pair 0 with 1 and leave one 1. If they are nonadjacent with distinct pins, the hits are 0,1,1,2; pair them all. If they share a pin, the hits are 0,1,1,1; leave two ones. These are the leftovers for pairing *within blocks*. In a general graph, pairing between blocks can do better.

For a useful count, write I(G) for the number of independent sets, including the empty set. Write F for the graph after deleting u,v, and A,B for their respective open neighborhoods in F. The number of blocked sets is exactly I(F) - I(F-A) - I(F-B) + I(F-(A union B)). This needs no pin labels.

## A tree with many hits that no matching can pair

Join the centers u,v of two stars by an edge. Give each center n leaves (n at least 1). Give each center one private pin. Index all 2n leaves from 0 through 2n-1 and give leaf i exactly 4 times 2^i private pins. No pin touches two vertices. Take p equal to the number of pins. The number of independent sets is b = 4^n + 2^(n+1).

Each leaf subset S has its own hit 4k, where k is its binary mask. If S is nonempty and uses only one side, one center can be added and the pair is 4k,4k+1. If S uses both sides, neither center can be added. Its hit 4k has no neighbor at distance one *anywhere* in the multiset: the previous block ends at most at 4k-3 and the next starts at least at 4k+4. There are (2^n-1)^2 such subsets. The empty block leaves one more hit 1. Hence the minimum number left over by **any** matching at distance one is exactly (2^n-1)^2+1. Dividing by b gives a limit of one.

There really are two binary carries. In the sum of powers with exponents p-h, the two hit-1 terms carry into the unique hit-0 term, which carries to exponent p+1. All other hits are distinct and at least four. No further carry is possible. Thus p is the smaller pin count and b-popcount(a)=2 for every n. Empty padding preserves the example. The [checker](ramsey_two_carry_unpaired.py) tests the formula against independent-set enumeration and unrestricted consecutive matching on small trees; the proof above covers all n.

**Unanswered:** This family does not exhibit a signature shared by two graph orders. An absolute bound from two carries alone is impossible. A bound that also uses the second realization, or a criterion that pairs the same isolated hits on *both* sides of a signature identity, is still possible.
