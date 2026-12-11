{-# OPTIONS --cubical --safe #-}
module MarkedSquareFork where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; _+_; _*_; _==_; _-_)
open import Agda.Builtin.Cubical.Path using (_≡_)

-- Input presentation: an oriented square, with one corner and spoke at each index.
data I : Set where a b c d : I
next : I → I
next a = b
next b = c
next c = d
next d = a
num : I → Nat
num a = 0
num b = 1
num c = 2
num d = 3

data Old : Set where corner spoke : I → Old
data Increment : Set where first second : Increment
data Layer (A : Set) : Set where pole : Layer A; arm : A → Layer A
data PairRole : Set where inner outer : I → PairRole
Fresh : Increment → Set
Fresh first = Layer PairRole
Fresh second = Layer I

-- Gaussian quarter-turn convention: C_next = -4 C, hence the directed
-- edge difference U = C_next - C = -5 C. Two further turns finish a sector.
open import Agda.Builtin.Nat using (mod-helper)
red : Nat → Nat
red x = mod-helper 0 16 x 16
quarter : Nat → Nat
quarter x = red ((17 - 4) * x)
C : I → Nat
C a = 1
C b = quarter 1
C c = quarter (quarter 1)
C d = quarter (quarter (quarter 1))
turn : Nat → Nat
turn x = red ((quarter 1 - 1) * x)
oldPoint : Old → Nat
oldPoint (corner i) = C i
oldPoint (spoke i) = turn (C i)
newPoint : Fresh first → Nat
newPoint pole = 0
newPoint (arm (inner i)) = turn (turn (C i))
newPoint (arm (outer i)) = turn (turn (turn (C i)))

-- First sign is the nonsquare class in this orientation. Use Euler's test.
sq : Nat → Nat
sq x = red (x * x)
contact : (k : Increment) → Fresh k → Old → Bool
contact first n o = sq (sq (sq (red ((newPoint n + 17) - oldPoint o)))) == 16
contact second pole o = false
contact second (arm i) (corner j) = num i == num j
contact second (arm i) (spoke j) with num (next (next i)) == num j
... | true = true
... | false = num (next j) == num i

sector : (i : I) → turn (turn (turn (turn (C i)))) ≡ C (next i)
sector a _ = C b
sector b _ = C c
sector c _ = C d
sector d _ = C a
