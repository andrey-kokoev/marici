# All shared two-carry signatures at b=15

**Result.** If the two-carry lower pin signature is shared by the two different nonneighbor orders at $b=15$, the top degree cannot cancel. Once both lower shapes fit, the required positive integer balance ratio is at most $4/7$. This is uniform both in the signature and in the number of empty pins. It does not require the full upper weights or a calculation of a cover row.

## From two pairings to a bounded overlap

The two nonneighbor graphs with 15 independent sets are $X=K_2\sqcup P_3$ and $Y=K_{3,3}$. In the smaller pin class write $p=\lfloor\log_2 a\rfloor-1$. No vertex can be untouched on either shape: toggling it on the empty set and on two nonneighbor singletons would use at least three carries. Thus the largest exponent is unique; both reverse splits must be on the top digit and one of its halves. The lower signature is uniquely determined by $a,p$. The only hit count that can repeat is one, twice or three times.

There are at least two singleton-hit vertices. Any two must dominate: a third vertex adjacent to neither would give a forbidden repetition by adding one or the other, as in the [endpoint argument](ramsey_diagonal_endpoint_test.md). Three singleton-hit vertices are impossible on $X$ (two would be in the same component) and on $Y$ (two would be on the same side). The two are on opposite sides of $Y$ and so cannot share a pin. Thus a shared signature has exactly two one-hit sets. On either shape both singleton pins are private: any other vertex sharing one is nonadjacent to its singleton vertex, and toggling that vertex would repeat a hit count of at least two.

On $X$, let the edge be $uA$ and the path $CvD$, with private pins on $u,v$. Use $A,C,D$ also for the three remaining pin sets; these have no mutual independence restrictions. On $Y$, each side has a private singleton plus two other pin sets, and pins on different sides are disjoint. Discard the common hits $0,1,1$. What remains on $Y$ is six disjoint consecutive pairs. Their six starts must partition into triples $s<t<u$ with $u\le s+t$ (two set sizes and their union size). This condition is also sufficient. The pin cost of such a partition is two private pins plus the two union sizes.

On $X$, four consecutive pairs start at $|A|,|C|,|D|,|C\cup D|$. The four remaining singleton positions are $2,|A\cup C|,|A\cup D|,H=|A\cup C\cup D|$. They are strictly ordered after exchanging the two leaves if necessary: all counts from 2 on are distinct. Superpose the pairings on the number line. Common pairs drop out; the other pairs form alternating paths joining the first singleton position to the second, and the third to the fourth. Paths cannot cross a missing integer or pass another endpoint. If a path uses $l$ edges from the four $X$ pairs it has length $2l+1$. The sum of the two lengths is at most ten. In particular $N=|A\cup C|\le11$.

## Finite classification with one free integer

Inside $A\cup C$ specify $|A|,|C|$ and the three counts of $D$ in $A$ only, $C$ only, and their intersection. These are bounded by 11. The only unbounded variable is $x=|D\setminus(A\cup C)|$, with $H=N+x$. The [checker](ramsey_fifteen_templates.py) enumerates just these bounded Venn counts. For each it applies the necessary and sufficient consecutive-pair and triple tests above, not a graph or cover census.

Six positions are constant and at most 12; the other six are $x$ plus offsets between zero and 12. For $x\ge25$ they pair separately. A triple containing one high and two low starts cannot pass the union test, since the sum of two low starts is at most 24. Therefore one triple is low and one is high. Two high starts always have sum at least the third. All other tests depend only on offsets. Checking $x=25$ thus certifies the entire tail. The finite prefix $0\le x<25$ is checked independently.

In the tail $N=7$: in the low block all six distinct positions lie between 2 and $N$, and the alternating path from 2 to $N$ cannot leave that block. It fills the interval. Hence the low counts are $2,3,4,5,6,7$, with $|A|,|C|$ equal to 3 and 5 in either order. For the three surviving templates the six high offsets are:

| Template | Offsets added to $x=H-7$ | Number of bounded Venn choices in the tail |
|---|---|---:|
| I | 1, 2, 4, 5, 6, 7 | 1 |
| II | 2, 3, 4, 5, 6, 7 | 2 |
| III | 1, 2, 3, 4, 6, 7 | 1 |

This normal form is already exact for every $H\ge16$, by the prefix check. No signature occurs for $H<13$. At $H=13$ only II occurs; at 14 all three occur; at 15 all three plus the exceptional list $0,1,1,2,\ldots,11,14,15$ occur. Some small signatures have extra Venn realizations, included in the weights. In every case the least pin count for sharing on $Y$ is $H+7$, whereas $X$ uses precisely $H+2$ nonempty pins. Empty padding is unrestricted thereafter.

## Why the upper weight wins on the entire class

Use one fixed labeling of $X$ for both weights. For each admissible Venn pattern the lower profile count is four times the multinomial of its multiplicities: two choices of edge endpoint and two choices of smaller-union leaf. The singleton pins each occur once. Besides the $x$ pins on $D$ alone, all nonempty multiplicities are bounded. In the regular range $x\ge9$ the total lower weight has the form $W_p=L p!/(e!x!)$ for a constant $L$ per template, where $e=p-H-2\ge5$ is the number of empty pins.

It suffices to exhibit one profile in each upper class. The checker gives the independent type multiplicities explicitly. At $H=16$, $p=23$ ($x=9,e=5$), it checks their independent-set counts exactly. A gap increment adds a type-$D$ pin and increments $p$; only the independent sets avoiding $D$ double their contribution. The checker verifies that the *sum* of contributions avoiding $D$ is the same in the upper witness and in the fixed low block of the lower signature. The other contributions are equal in total at the base point, and do not change with the gap increment. This proves validity of the same witnesses for every gap. Adding an empty pin doubles all contributions on both sides.

For these witnesses the multiplicity of type $D$ is $x-\delta$ with $\delta\ge0$, the number of empty upper pins is $e-\eta$ with $\eta\ge0$, and all other multiplicities are constant. Consequently the witness weight divided by $15(p+1)W_p$ is a positive constant times

$$\frac{x!}{(x-\delta)!}\frac{e!}{(e-\eta)!}.$$

This product cannot decrease with either variable. The bounded prefix at $H=13,14,15$ has separate witnesses where needed: each has at least one more nonempty pin than the lower profiles, so its relative weight cannot decrease with empty padding. In every base case the checker verifies $7\cdot15(p+1)W_p\le4W_{p+1}^{\rm witness}$. Therefore $0<15(p+1)W_p/W_{p+1}\le4/7<1$ everywhere on the shared class. Computing the hundreds of other upper profiles would not strengthen the noncancellation conclusion.

**Scope.** This rules out simultaneous endpoint cancellation for every two-carry diagonal pair at $b=15$: if the bottom has just one order it has one sign; if both orders fit at the smaller pin count, their signature is shared and the top survives by this result. If only one pin count fits, the top itself has one sign. Together with the earlier small-base exclusion this settles the endpoint question for two carries through $b=15$, not for arbitrary $b$. Run `python research/grothendieck/ramsey_fifteen_templates.py` to replay the finite parts of the proof.
