{-# OPTIONS --safe --cubical #-}
module PGABoundaryReadback where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Int using (Int; pos; negsuc)
import Agda.Builtin.Nat as N
import ReflectedPGACarrier as C
import PGAMarkedReflection as M
open M using (Point; pt; join; mirror; same; _+_; _-_; _*_; _++_)

-- Unordered finite-carrier reduction. Distance is compared only within a
-- perpendicular. Repeated representatives of the same point are not ties.
-- A tie at the minimum between distinct sites rejects the cut.
data Min : Set where
  empty : Min
  best : Point → Bool → Min

lt : Int → Int → Bool
lt (pos i) (pos j) = i N.< j
lt (negsuc i) (negsuc j) = j N.< i
lt (negsuc _) (pos _) = true
lt (pos _) (negsuc _) = false

-- Numerators of affine differences, with common denominator w(a) w(b).
dx dy : Point → Point → Int
dx (pt x y w) (pt X Y W) = X * w - x * W
dy (pt x y w) (pt X Y W) = Y * w - y * W
sq : Int → Int
sq x = x * x
d2 : Point → Point → Int
d2 a b = sq (dx a b) + sq (dy a b)
closer : Point → Point → Point → Bool
closer o a b = lt (d2 o a * sq (Point.w b)) (d2 o b * sq (Point.w a))
perp parallel : Point → Point → Point → Point → Bool
perp a b c d = C.eq (dx a b * dx c d + dy a b * dy c d) (pos 0)
parallel a b c d = C.eq (dx a b * dy c d) (dy a b * dx c d)

insert : Point → Point → Min → Min
insert o x empty = best x true
insert o x (best y unique) with closer o x y | closer o y x
... | true | _ = best x true
... | false | true = best y unique
... | false | false = best y (C.and unique (same x y))

nearest : (Point → Bool) → Point → List Point → Min
nearest ok o [] = empty
nearest ok o (x ∷ xs) with ok x | same o x
... | true | false = insert o x (nearest ok o xs)
... | _ | _ = nearest ok o xs

-- Take the unique live intersection of the perpendicular bisector of pq
-- and the parallel to pq through the recovered root-side vertex.
wing : Point → Point → Point → Point → Bool
wing p q a z = C.and (parallel p q a z)
  (C.eq (d2 p z * sq (Point.w q)) (d2 q z * sq (Point.w p)))

read : Point → Point → List Point → Maybe (List Point)
read p q xs with same p q | C.and (M.contains xs p) (M.contains xs q)
... | false | true with nearest (perp p q p) p xs | nearest (perp p q q) q xs
...   | best a true | best r true with nearest (wing p q a) a xs
...     | best s true = just (r ∷ s ∷ a ∷ [])
...     | _ = nothing
read p q xs | false | true | _ | _ = nothing
read p q xs | _ | _ = nothing

-- Enumerate precisely the same four forward image operations as the
-- pullback, now for an arbitrary ordered marked boundary (no fitted chart).
images : List Point → Point → List Point → List Point
images seed last [] = []
images seed last (b ∷ bs) = M.map (mirror (join last b)) seed ++ images seed b bs
up : Point → Point → List Point → List Point
up p q rest = images vs q (M.G.snoc rest p) ++ vs where vs = p ∷ q ∷ rest

-- Only the directed mark and the present carrier enter the cut.
cycle : Point → Point → Maybe (List Point) → Maybe (List Point)
cycle p q nothing = nothing
cycle p q (just rest) = read p q (up p q rest)

module RoundTrip (p q : Point) (rest : List Point)
                 (recovers : read p q (up p q rest) ≡ just rest) where
  twice : cycle p q (cycle p q (just rest)) ≡ just rest
  twice rewrite recovers = recovers

checked : read M.p M.q (up M.p M.q M.rest) ≡ just M.rest
checked = refl
double : cycle M.p M.q (cycle M.p M.q (just M.rest)) ≡ just M.rest
double = RoundTrip.twice M.p M.q M.rest checked

-- Independent input: no copy membership, ordered boundary or repeated seed
-- representatives in this row-major list. This check guards against replay.
from-unlabelled : read M.p M.q M.expected ≡ just M.rest
from-unlabelled = refl

-- A rotated, translated and reflected frame, with a vertical mark.
place : Point → Point
place (pt x y w) = pt (y + w) (x - w) w
p′ = place M.p
q′ = place M.q
rest′ = M.map place M.rest
moved : read p′ q′ (up p′ q′ rest′) ≡ just rest′
moved = refl
moved-double = RoundTrip.twice p′ q′ rest′ moved

-- Check the failure branches rather than silently choosing a side or filling
-- in the missing intersection from a template.
missing : read M.p M.q (M.p ∷ M.q ∷ M.r ∷ M.a ∷ []) ≡ nothing
missing = refl
tie : read M.p M.q (pt (pos 2) (negsuc 0) (pos 1) ∷ M.expected) ≡ nothing
tie = refl
