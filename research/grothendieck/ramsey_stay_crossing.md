# Cross a stay with both increase gaps variable

For a specified old triangle-free graph $G$ of independence number $A$ and cover size three, count extensions with word $I^a S I^b$. Sum over $G$ with its labeled prefix weight for a history population. The outgoing profile has the form

$$N(a,b)=\sum_d C_d(a)d^b,\qquad C_d(a)=\sum_{B,p}w_{B,p,d}(a)_p B^{a-p}.$$

Here $(a)_p$ is a falling factorial; omit terms with $p>a$ and use $0^0=1$. The [integer coefficient lists](ramsey_stay_crossing.json) give the tuple order $[B,p,d,w]$. No values at sample gaps are used to derive them. For `IISSS` there are 6 labeled pentagon fillings and 56 collected terms. For `IIISSS` there are 508 fillings on 15 shapes and 108 collected terms. In both lists only $p=0,1$ survive. This is a statement about the two computed lists, not a general degree bound.

## The crossing rule

Call the named vertex at the middle S step $v$. Choose its independent old support $D$. Fix the first old maximum set $M$ missed by every one of the $a$ early supports, using any fixed order of the old maxima. Such a common set is necessary and sufficient for the pure prefix: a maximum set of size $A+a$ contains every early vertex and an old maximum. Thus early vertices have no edges to one another. Each early letter specifies its old support disjoint from $M$ and one bit for an edge to $v$. This full support must be independent on $H=G+v$; in particular a support containing $v$ must miss $D$. The alphabet has at most 16 letters here. Reject used-letter sets that also miss an earlier maximum. This choice marks the actual first surviving maximum, not each maximum separately.

For independent $T$ in $H$, write $h(T)$ for the number of early vertices whose full support hits $T$. The largest independent extension of $T$ has size $a+|T|-h(T)$. No $T$ has size greater than $A+1$. A middle stay is therefore equivalent to requiring **every** size-$(A+1)$ set to be hit. On that event the post-stay maximum sets come from exactly two cases:

* $|T|=A$, no hits: add all early vertices;
* $|T|=A+1$, exactly one hit: add all early vertices except the unique hitter.

This explains what the crossing must remember. The set of used letter types resolves the zero-hit tests. For each size-$(A+1)$ test hit by exactly one **type**, also distinguish one occurrence of that type from at least two. If it is unique, the same exceptional early vertex must be used wherever that type appears in different tests. No larger multiplicity changes the maximum-set list in complement form.

## Collect the two variable gaps

The complements of those maxima are four-vertex covers; they contain vertices of $H$ and at most one early vertex each. For $b$ final increases, all late vertices must have no mutual edges and miss a common post-stay maximum. Hence their supports are independent subsets of one common cover. Include and exclude over the candidate covers. An intersection with $d$ independent subsets contributes $d^b$, including the empty support. A construction can instead retain the covers that still contain every chosen support and accept a sequence once when at least one cover remains; do not construct once per cover.

For the early gap, partition the used types into $j$ critical types used once, $h$ critical types used at least twice, and $r$ other types used at least once. For this choice the number of ordered early assignments is

$$a![z^a]z^j(e^z-1-z)^h(e^z-1)^r.$$

It multiplies the outgoing late profile. Expand the polynomial in $z,e^z$ to obtain the displayed falling-factorial and power basis. Group equal triples $(B,p,d)$ only at the end. To construct actual labeled fillings rather than sum signed terms, assign the named early slots with the required multiplicities, install the middle support, and use the late support rule above. Deletion gives unique choices in reverse.

## Two useful negative tests

On six vertices the cycle and the complete bipartite graph $K_{3,3}$ each have precisely their two color classes as maximum independent sets. Both therefore give $2\,8^a-1$ for *every* pure-increase gap. Yet the cycle has three legal stays (the opposite pairs), and $K_{3,3}$ has none. Per parent their counts for $I S I$ are 8,588 and 7,397. Both are reached by `IIISSS`. Thus even a complete incoming pure-increase profile cannot serve as the only input to the crossing.

On the pentagon, first add three isolated early vertices, then take $D$ empty. Join the middle vertex to one or two of these three. Both choices give a stay and use precisely the same two early letter types (adjacent to $v$, not adjacent). The next increase counts are 33 and 22. Presence alone therefore cannot replace the singleton test above.

## Verification and scope

From this directory under Linux/WSL:

```
g++ -O3 -std=c++17 ramsey_stay_crossing.cpp -o /tmp/ramsey-cross
python3 ramsey_stay_crossing.py /tmp/ramsey-cross
```

The checker derives the coefficients with the same rule for all source shapes. It compares each applicable word through order ten with shape/order data and direct extensions, then compares the entire rows $a+b+1=5,7$ with the separate four-family one-stay formula. It checks both counterexamples. The signed coefficients answer every pure suffix length; they have not been proved to retain the information for another stay. The structural crossing can of course be run again on a full graph. This is not yet iteration on the collected coefficients alone.
