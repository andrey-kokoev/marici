# Five-index closure of the corrected reversible witness seed

**Lemma.** Let `a1,b1,a2,b2,b3` be distinct indices. Prescribe the seed below and require a total symmetric operation `T` with `T(x,T(x,y)) = y`. There is exactly one completion on these five named indices. Its only diagonal self-return is `T(b2,b2) = b2`. The minimum size is five if diagonal self-returns are permitted and six if they are forbidden.

```
seed   a1  b1  a2
 a1    b1  a1  b2
 b1    a1  a2  b1
 a2    b2  b1  b3
```

**Proof of uniqueness at five.** Each row is an involution and thus a permutation. By reversibility the first row at `b2` returns `a2`. Its only unused value is now `b3`, so `T(a1,b3)=b3`. By symmetry and reversal `T(b3,b3)=a1`. Row `b1` still needs the values `b2,b3` in its last two cells. It cannot return `b3` at `b3`, since that would force `T(b3,b3)=b1`. Hence `T(b1,b3)=b2`. Reversing and transposing these entries and the seed leaves only the diagonal of `b2` unfilled, where its row needs `b2`.

```
       a1  b1  a2  b2  b3
 a1    b1  a1  b2  a2  b3
 b1    a1  a2  b1  b3  b2
 a2    b2  b1  b3  a1  a2
 b2    a2  b3  a1  b2  b1
 b3    b3  b2  a2  b1  a1
```

**Existence and the six-index control.** Set `T(x,y) = 1-x-y` modulo `n`. This is symmetric, and applying row `x` twice returns `y`. For `n=5` assign the labels in displayed order to `(0,1,4,2,3)`; this realizes the table. For `n=6` use `(0,1,5,2,3)`; this realizes the same seed. The sixth value `4` occurs at `T(a1,b3) = 1-0-3 mod 6`; `T(b2,b3)` instead returns `2` (`b2`). A self-return would require `3x = 1` modulo six, which is impossible. Since the unique five-index completion has a self-return, six is minimal under the added prohibition.

**Scope.** This is uniqueness for the specified seed on named labels, not a classification of all five-element tables. The indices have not been identified with Ramsey vertices; the lemma does not imply a Ramsey threshold.

[Executable verification](checkers/five_index_reversible_witness_closure.py)
