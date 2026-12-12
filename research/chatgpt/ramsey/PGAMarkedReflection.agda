{-# OPTIONS --safe --cubical #-}
module PGAMarkedReflection where

open import Agda.Builtin.Int using (Int; pos; negsuc)
open import Agda.Builtin.Nat as N using (Nat; zero; suc)
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import ReflectedPGACarrier as C
import PGABoundaryPullback as B

-- Exact homogeneous arithmetic. No normalization, division or line lookup.
-- Domain: finite points (w nonzero), and nonzero finite mirror lines.
-- The zero triple produced by a degenerate join is NOT a geometric point.
natDifference : Nat → Nat → Int
natDifference zero zero = pos 0
natDifference zero (suc j) = negsuc j
natDifference (suc i) zero = pos (suc i)
natDifference (suc i) (suc j) = natDifference i j

_+_ : Int → Int → Int
pos m + pos n = pos (m N.+ n)
negsuc m + negsuc n = negsuc (suc (m N.+ n))
pos m + negsuc n = natDifference m (suc n)
negsuc m + pos n = pos n + negsuc m
_-_ : Int → Int → Int
a - b = a + C.neg b
_*_ : Int → Int → Int
pos m * pos n = pos (m N.* n)
pos m * negsuc n = C.neg (pos (m N.* suc n))
negsuc m * pos n = C.neg (pos (suc m N.* n))
negsuc m * negsuc n = pos (suc m N.* suc n)
infixl 6 _+_ _-_
infixl 7 _*_

record Point : Set where
  constructor pt
  field x y w : Int
record Line : Set where
  constructor ln
  field a b c : Int
join : Point → Point → Line
join (pt x y w) (pt X Y W) = ln (y * W - w * Y) (w * X - x * W) (x * Y - y * X)
mirror : Line → Point → Point
mirror (ln a b c) (pt x y w) = pt (d * x - a * h) (d * y - b * h) (d * w) where
  d = a * a + b * b
  h = pos 2 * (a * x + b * y + c * w)
module G = B.Boundary join mirror

-- Equality on finite projective representatives. Invalid triples never match.
same : Point → Point → Bool
same (pt x y w) (pt X Y W) with C.eq w (pos 0) | C.eq W (pos 0)
... | false | false = C.and (C.eq (x * W) (X * w)) (C.eq (y * W) (Y * w))
... | _ | _ = false
contains : List Point → Point → Bool
contains [] z = false
contains (p ∷ ps) z = C.or (same p z) (contains ps z)
point : Nat → Nat → Point
point x y = pt (pos x) (pos y) (pos 1)
p = point 0 0
q = point 2 0
r = point 2 1
s = point 1 2
a = point 0 2
rest = r ∷ s ∷ a ∷ []
seed = contains (p ∷ q ∷ rest)
peak = G.grow seed p q rest

-- Independent finite comparison: compare the two finite image constructions in
-- both directions, not just the number of hits. No candidate point scan in grow.
map : ∀ {X Y : Set} → (X → Y) → List X → List Y
map f [] = []
map f (x ∷ xs) = f x ∷ map f xs
all : ∀ {X : Set} → (X → Bool) → List X → Bool
all f [] = true
all f (x ∷ xs) = C.and (f x) (all f xs)
row : Nat → List Int → List Point
row j = map (λ i → pt i (pos j) (pos 1))
_++_ : ∀ {X : Set} → List X → List X → List X
[] ++ ys = ys
(x ∷ xs) ++ ys = x ∷ (xs ++ ys)
infixr 5 _++_
expected = row 0 (negsuc 1 ∷ pos 0 ∷ pos 2 ∷ pos 4 ∷ []) ++
           row 1 (negsuc 1 ∷ pos 2 ∷ pos 3 ∷ []) ++
           row 2 (negsuc 0 ∷ pos 0 ∷ pos 1 ∷ pos 3 ∷ pos 4 ∷ []) ++
           row 3 (pos 1 ∷ pos 2 ∷ pos 3 ∷ []) ++ row 4 (pos 0 ∷ pos 2 ∷ [])
forward = all peak expected
inside = contains expected
noExtra = C.and (all inside (p ∷ q ∷ rest)) (all (λ l → all (λ z → inside (mirror l z)) (p ∷ q ∷ rest))
             (join q r ∷ join r s ∷ join s a ∷ join a p ∷ []))
correct : C.and forward noExtra ≡ true
correct = refl
