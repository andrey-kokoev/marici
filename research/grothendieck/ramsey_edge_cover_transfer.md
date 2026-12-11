# An edge transfer lowers the cover size at every root degree

The high-degree rule forces the root into a minimum cover. At low degrees there need not be a forced endpoint, but every cover must contain **at least one endpoint** of a specified edge. This gives a reduction even when neither endpoint is forced. It uses a pair statistic on smaller covers, not an eight-cover calculation.

## Transfer

For a triangle-free source $B$ on $n=L-2$ fixed labels let $b=\tau(B)$. Let $I$ be its independent sets. Let $J\subseteq I$ consist of the sets that meet **every** maximum independent set of $B$. Equivalently, $X\in J$ iff no minimum cover of $B$ contains $X$. Define

$$K(F;t)=\sum_{X\in F} t^{|X|}\,\#\{Y\in F:X\cap Y=\varnothing\}.$$

Let $A_b(n;t)$ and $D_b(n;t)$ be the sums of $K(I;t)$ and $K(J;t)$ respectively over labeled sources of cover size $b$. Treat negative cover indices as zero. For $d>0$,

$$\binom{L-2}{d-1} C_k(L,d)=[t^{d-1}]\left(A_{k-1}-D_{k-1}+D_{k-2}\right)(L-2;t).$$

**Proof.** Fix the root $r$ and one of its prescribed neighbors $v$. Delete both. Their other neighbor sets $X$ and $Y$ must be independent in the remaining graph and disjoint from one another. These conditions suffice for triangle-freeness. In the extension, taking both endpoints and a minimum cover of $B$ costs $b+2$. Taking just one endpoint costs $b+1$ exactly when a minimum cover of $B$ can cover the neighbors of the omitted endpoint. Hence the cost is $b+2$ precisely for an ordered disjoint pair in $J\times J$, and $b+1$ otherwise. This is an existence test: if both endpoints can be omitted in different minimum covers, the extension still counts only once. Dividing by the binomial fixes the other $d-1$ neighbors of the root. There is no factor of $d$: $v$ was fixed, not summed over.

For $d=0$, let $N_k(n)$ be the unrooted labeled count. Then $C_k(L,0)=N_k(L-1)$ and

$$N_k(n)=N_k(n-1)+\sum_{d=1}^{n-1}\binom{n-1}{d}C_k(n,d),\qquad N_k(0)=[k=0].$$

The two terms distinguish whether a specified label is isolated. Thus no degree needs a mark of size $k$ to compute $C_k$ by this transfer.

## Which information survives?

It is not enough to know how often one attachment blocks all maximum independent sets. Consider the two graphs on labels `abcdefg` with edge lists

```
ab be cf cg df dg ef eg
ae bc bf cg de df eg fg
```

Both have degree sequence $(1,2,2,2,3,3,3)$. By size $0,\ldots,4$, both have $(1,7,13,7,1)$ independent sets, of which $(0,4,10,6,1)$ are blockers. Nevertheless, the coefficients of $t^2$ in $K(J;t)$ are **74 and 72**. The relative positions of the two attachments matter. This rules out deriving the blocker-pair statistic *per source* from those marginals. It does not rule out identities after summation over sources.

## Reusable powers without enumerating source graphs

The [prototype](ramsey_edge_cover_transfer.py) derives two power bases for each smaller mark size $b$: shift one ($A_b-D_b$) and shift two ($D_b$). Neither the coefficients nor the number of fixed outside labels depend on $L$ or $d$. A term has the form

$$\binom{n}{b}\,c\binom{n-b}{j} t^e(a+zt)^{n-b-j},\qquad j\le b.$$

Here is why the union cancellation still works. Mark a minimum cover of $B$. For an independent marked subset $T$, let $r(T)$ count its outside neighbors. A deficient $T$ has $r(T)<|T|$ and invalidates the mark. Each tight $T$ gives the candidate minimum cover $M_T=(M\setminus T)\cup N_{\rm out}(T)$, where $M$ is the mark. Divide by the number of candidates, including $M$ itself. For fixed attachments the weight is zero on deficiency; otherwise it is a function only of the set of tight witnesses and their candidate covers.

Invert over the union $U$ of the retained tests: for each $V\subseteq U$ use only tests contained in $V$, with sign $(-1)^{|U|-|V|}$. This isolates the terms with union exactly $U$. In the family expansion, the zero-on-deficiency factor is the product of $(1-\mathbf{1}_{\rm deficient})$ over tests. Expand the remaining function on subsets of tight witnesses by ordinary inclusion-exclusion. Toggling a selected deficient intersection therefore changes the sign but does not change the tight-witness weight. The prefix pairing of [4411](../../src/ledger/20261130-4411%20Deficient%20Intersections%20Cancel%20the%20Excess%20Cover%20Terms.md) still removes all terms with more than $|U|$ pinned labels.

After assigning the mark and the pins to the two arms, every free source label has one of $h$ types that avoid $U$. No such label lies in a candidate cover. Of these types $f_X$ permit placing the label in $X$, and $f_Y$ permit placing it in $Y$. Thus the unrestricted per-label factor is $h+f_Y+f_Xt$. To count the shift-one event, add the case where $X$ fits and the case where $Y$ fits, then subtract their intersection. For those three cases the free factors are $h+f_Y$, $h+f_Xt$, and $h$, respectively. The intersection test allows **different** candidate covers for the two arms. These four powers give the stated basis.

## Checks and limit

`python research/grothendieck/ramsey_edge_cover_transfer.py` builds the transfer powers for $b=0,1,2,3$ and checks all root degrees for $k=1,2,3,4$ and $2\le L\le20$ against the separate saved bases. For a separate eight-cover check, run `--source-catalogue 12 8 r36_10.g6` or `--source-catalogue 13 8 r36_11.g6.gz`. These source catalogues contain every required shape: at orders 10 and 11 the relevant independence numbers are respectively 3–4 and 4–5. Neither check enumerates the twelve- or thirteen-vertex finishes. All positive degrees agreed with the signed tables; for example $C_8(12,3)=2{,}963{,}520$ and $C_8(13,3)=2{,}691{,}418{,}389{,}660$.

This reduces an ordinary coefficient to richer statistics at the two preceding cover sizes. It is **not** a recurrence on the ordinary coefficient tables alone. In fact these two pair statistics do not propagate themselves source by source; see the two-step test below. No full eight-cover table was generated.

## Two steps: an exact update and a collision

Define the deletion loss $h_B(S)=a-\alpha(B-S)$, where $a=\alpha(B)$. An independent attachment blocks all maximum sets exactly when its loss is positive. Let $G$ be the edge extension with endpoints $r,v$ and arms $X,Y$ as above. Put $g=\alpha(G)-a=\max(0,1-h_B(X),1-h_B(Y))$. For any deletion $S$, set $T=S\cap V(B)$. Then

$$h_G(S)=g+\min\bigl(h_B(T),\ h_B(T\cup X)-1\ [r\notin S],\ h_B(T\cup Y)-1\ [v\notin S]\bigr).$$

The brackets here are **conditions for including a term**, not multipliers. An independent set in $G-S$ takes neither new endpoint, just $r$, or just $v$. Maximizing its size in these three cases gives the identity. In particular, if $g=1$, a blocker test only needs zero versus positive source losses. If $g=0$, it may need to distinguish loss one from loss two. In general, to compute a loss capped at $p\ge1$, source losses capped at $p+1$ suffice. The full loss function is an exact state but is not a compression: its values give the independence number of every induced subgraph.

**The pair polynomials fail as a source state.** Take the following triangle-free graphs on labels `abcdefgh`:

```
ac ad be bf cg ch dg dh eg eh fg fh
ab ag bh ce cf cg de df dg eh fh gh
```

Both have cover size four and degree sequence $(2,2,3,3,3,3,4,4)$. Both have the same full pair polynomials: in ascending power order $K(I)=(37,218,332,174,32)$ and $K(J)=(0,0,12,6,0)$. Extend by an edge whose root has degree two. Both sources give 218 ordered choices, all with cover shift one. Extend once more with a degree-two root and require cover shift two. Summing the ordered choices over the first extensions gives **12,638** from the first source and **12,644** from the second. These are counts for fixed endpoint labels with the other neighbor summed, not counts per specified neighbor set. This disproves an update from the two source polynomials even after pooling the first attachments. It does not disprove a recurrence using more data or an identity after summation over all source graphs.

**Arbitrary depth, even for connected sources.** Start with $m$ paths $a_i-c_i-b_i$ and add a bridge from $c_i$ to $a_{i+1}$ for each successive pair. Let $S$ be all $2m$ leaves of the original paths. Close each path to a five-cycle by adding an edge and attaching its two endpoints to opposite leaves. This is a sequence of legal triangle-free edge extensions. The independence number stays $2m$: each local path or cycle permits at most two, and all original leaves remain independent. After deleting $S$, the $m$ centers are isolated and each added edge contributes one more independent vertex. After $i$ steps the loss is therefore $m-i$. In the final graph, every maximum set avoiding $S$ uses all $m$ centers and one endpoint per added edge. Its restriction to the source has deficit $m$. No fixed list of the top independence-size layers contains all such witnesses for arbitrarily many steps. This is a witness-depth obstruction, **not** a proof that no compressed state can infer the answer.

[Reproducible check](ramsey_iterated_edge_transfer.py): run `python research/grothendieck/ramsey_iterated_edge_transfer.py`. It checks the collision without a catalogue and checks the exact update on every deletion mask along the examples with one, two and three paths. The argument above covers all $m$. For the sum over labeled sources rather than a specified continuation, see [what cancels after pooling two edge extensions](ramsey_pooled_edge_transfer.md).
