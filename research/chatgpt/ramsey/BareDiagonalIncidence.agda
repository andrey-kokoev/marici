{-# OPTIONS --cubical --safe #-}
module BareDiagonalIncidence where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; _+_; _*_; _==_)
open import Agda.Builtin.Cubical.Path using (_≡_)
import PairForwardSeed as P
open import PentagonForwardMark using (walk; forward)

-- These are vertex types, not positive-order witnesses at [1,1].
data Empty : Set where
data Single : Set where origin : Single
birth : Empty → Single
birth ()

-- Homogeneous affine chart in the real projective plane. Natural
-- coefficients suffice here: move negative terms across the equality.
-- PGA line wedge point vanishes iff a*x + b*y = c*w for line (a,b,-c).
record Point : Set where
  constructor pt
  field x y w : Nat
record Line : Set where
  constructor ln
  field a b c : Nat
incident : Line → Point → Bool
incident (ln a b c) (pt x y w) = (a * x + b * y) == c * w

-- Construction data: two ordered coordinate axes, a unit, and the rule
-- to cut the far corner of a double-unit square at one unit on each side.
unit = 1
side = unit + unit
cut = side + unit
base : Single → Point
base origin = pt 0 0 unit
keep : Single → P.Pos
keep origin = P.p0
point : P.Pos → Point
point P.p0 = base origin
point P.p1 = pt side 0 unit
point P.p2 = pt side unit unit
point P.p3 = pt unit side unit
point P.p4 = pt 0 side unit
retains : (i : Single) → point (keep i) ≡ base i
retains origin _ = base origin

-- The five support lines are the four square sides and its cut.
support : P.Pos → Line
support P.p0 = ln 0 1 0
support P.p1 = ln 1 0 side
support P.p2 = ln 1 1 cut
support P.p3 = ln 0 1 side
support P.p4 = ln 1 0 0
some : (P.Pos → Bool) → Bool
some f = P.or (f P.p0) (P.or (f P.p1) (P.or (f P.p2) (P.or (f P.p3) (f P.p4))))
contact : P.Pos → P.Pos → Bool
contact i j with P.eq i j
... | true = false
... | false = some (λ t → P.and (incident (support t) (point i)) (incident (support t) (point j)))

-- Every support contains exactly its two consecutive constructed points.
facetLaw : P.all (λ i → P.all (λ j → P.iff (incident (support i) (point j))
                        (P.or (P.eq i j) (P.eq (P.next i) j)))) ≡ true
facetLaw _ = true
sameAsBirth : P.all (λ i → P.all (λ j → P.iff (contact i j) (P.edge (P.at i) (P.at j)))) ≡ true
sameAsBirth _ = true

-- [1,1]: no vertex of either sign. [2,2]: no distinct pair.
noVertex : (i : Empty) → Empty
noVertex ()
noDistinctPair : (i j : Single) → i ≡ j
noDistinctPair origin origin _ = origin

-- [3,3]: test the incidence readout itself, not a stored adjacency row.
mixed : P.Pos → P.Pos → P.Pos → Bool
mixed i j k = P.or (P.eq i j) (P.or (P.eq i k) (P.or (P.eq j k)
  (P.iff false (P.and (P.iff (contact i j) (contact j k)) (P.iff (contact j k) (contact k i))))))
legal33 : P.all (λ i → P.all (λ j → P.all (mixed i j))) ≡ true
legal33 _ = true

-- The first support and the axis orientation mark the direction of travel.
output = forward (walk P.p0 (P.next P.p0) (P.next P.p1) (P.next P.p2) (P.next P.p3))
