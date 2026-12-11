{-# OPTIONS --cubical --safe #-}
module ProjectiveConeSeed where

open import Agda.Builtin.Nat using (Nat; zero; suc; _+_; _*_; _==_; _<_)
open import Agda.Builtin.Bool
open import Agda.Builtin.Cubical.Path using (_≡_)
import PairForwardSeed as P
open import PentagonForwardMark using (walk; forward)

-- Exact signed coefficients (p,n) denote p-n; equality is by cross sum.
record Z : Set where
  constructor diff
  field pos neg : Nat
plus times minus : Z → Z → Z
plus (diff a b) (diff c d) = diff (a + c) (b + d)
times (diff a b) (diff c d) = diff (a * c + b * d) (a * d + b * c)
minus (diff a b) (diff c d) = diff (a + d) (b + c)
is0 : Z → Bool
is0 (diff a b) = a == b
record Triple : Set where
  constructor vec
  field x y z : Z
cross : Triple → Triple → Triple
cross (vec a b c) (vec d e f) = vec (minus (times b f) (times c e))
  (minus (times c d) (times a f)) (minus (times a e) (times b d))
dot : Triple → Triple → Z
dot (vec a b c) (vec d e f) = plus (times a d) (plus (times b e) (times c f))
zeroVec : Triple → Bool
zeroVec (vec a b c) = P.and (is0 a) (P.and (is0 b) (is0 c))
record Point : Set where
  constructor pt
  field coord : Triple
record Line : Set where
  constructor ln
  field coeff : Triple
join : Point → Point → Line
join (pt a) (pt b) = ln (cross a b)
meet : Line → Line → Point
meet (ln a) (ln b) = pt (cross a b)
on : Point → Line → Bool
on (pt a) (ln b) = is0 (dot a b)
not : Bool → Bool
not true = false
not false = true

-- Construction resources, not graph vertices: one normalized projective
-- frame. Nothing in an empty point set can select such a frame by incidence.
o = diff 0 0
u = diff 1 0
A = pt (vec u o o)
B = pt (vec o u o)
H = pt (vec o o u)
Q = pt (vec u u u)
U = meet (join A H) (join B Q)
V = meet (join A Q) (join B H)

frameOK : P.or (on H (join A B)) (P.or (on Q (join A B))
  (P.or (on Q (join A H)) (on Q (join B H)))) ≡ false
frameOK _ = false
splitIncidence : P.and (on U (join A H)) (P.and (on U (join B Q))
  (P.and (on V (join B H)) (on V (join A Q)))) ≡ true
splitIncidence _ = true

-- [1,1] -> [2,2] -> [3,3]. First inclusion is empty. Only A survives
-- the second inclusion; B is born to make the edge on which we cone.
data None : Set where
data One : Set where star : One
emptyMap : None → One
emptyMap ()
place : One → Point
place star = A
keep : One → P.Pos
keep star = P.p0
point : P.Pos → Point
point P.p0 = A
point P.p1 = B
point P.p2 = V
point P.p3 = H
point P.p4 = U
kept : (i : One) → point (keep i) ≡ place i
kept star _ = A
singleton : (i j : One) → i ≡ j
singleton star star _ = star

-- Nonzero distinct projective points, not merely distinct raw triples.
distinct : P.all (λ i → P.and (not (zeroVec (Point.coord (point i))))
  (P.all (λ j → P.iff (P.eq i j) (zeroVec (Line.coeff (join (point i) (point j))))))) ≡ true
distinct _ = true

-- Subdivision: two distinct points on an apex line are adjacent iff
-- one is its split point. Collinearity alone would keep the shortcut.
cl : Point → Point → Line → Bool
cl x y l = P.and (on x l) (on y l)
contact : P.Pos → P.Pos → Bool
contact i j = P.and (not (P.eq i j)) (P.or (cl x y (join A B))
  (P.or (P.and (cl x y (join A H)) (has P.p4))
        (P.and (cl x y (join B H)) (has P.p2)))) where
  x = point i
  y = point j
  has : P.Pos → Bool
  has k = P.or (P.eq i k) (P.eq j k)
cycle : P.all (λ i → P.all (λ j → P.iff (contact i j) (P.or (P.eq (P.next i) j) (P.eq (P.next j) i)))) ≡ true
cycle _ = true
mixed : P.Pos → P.Pos → P.Pos → Bool
mixed i j k = P.or (P.eq i j) (P.or (P.eq i k) (P.or (P.eq j k)
  (not (P.and (P.iff (contact i j) (contact j k)) (P.iff (contact j k) (contact k i))))))
legal : P.all (λ i → P.all (λ j → P.all (mixed i j))) ≡ true
legal _ = true
mark = forward (walk P.p0 P.p1 P.p2 P.p3 P.p4)

-- Symmetric simple subdivision family: r internal vertices per apex
-- side, giving cycle length 3+2r. Labels increase in boundary order.
size : Nat → Nat
size zero = 3
size (suc r) = suc (suc (size r))
adj : Nat → Nat → Nat → Bool
adj n i j = P.or (suc i == j) (P.or (suc j == i)
  (P.or (P.and (i == 0) (suc j == n)) (P.and (j == 0) (suc i == n))))
index : P.Pos → Nat
index P.p0 = 0
index P.p1 = 1
index P.p2 = 2
index P.p3 = 3
index P.p4 = 4
oneSplit : P.all (λ i → P.all (λ j → P.iff (contact i j) (adj (size 1) (index i) (index j)))) ≡ true
oneSplit _ = true
noSplit : P.and (adj (size 0) 0 1) (P.and (adj (size 0) 1 2) (adj (size 0) 0 2)) ≡ true
noSplit _ = true
tooMany : (r : Nat) → let n = size (suc (suc r)) in P.and (4 < n)
  (not (P.or (adj n 0 2) (P.or (adj n 2 4) (adj n 0 4)))) ≡ true
tooMany zero _ = true
tooMany (suc r) _ = true
