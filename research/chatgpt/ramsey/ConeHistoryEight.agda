{-# OPTIONS --cubical --safe #-}
module ConeHistoryEight where

import ConeBirthHistory as H
import PairForwardSeed as P
open import PentagonForwardMark as M
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
import MarkedChain as K

-- Four sectors in cyclic order. Each has a corner and its spoke.
data Vertex : Set where c s : Direction → Vertex
next : Direction → Direction
next north = east
next east = south
next south = west
next west = north
eq : Direction → Direction → Bool
eq north north = true
eq east east = true
eq south south = true
eq west west = true
eq _ _ = false
red : Vertex → Vertex → Bool
red (c i) (c j) = P.or (eq (next i) j) (eq (next j) i)
red (c i) (s j) = eq i j
red (s i) (c j) = eq i j
red (s i) (s j) = eq (next (next i)) j

embed : H.Five → Vertex
embed v with H.slot v
... | P.p0 = c north
... | P.p1 = s north
... | P.p2 = s south
... | P.p3 = c south
... | P.p4 = c east
preserves : P.all (λ i → P.all λ j → P.iff (H.sign (H.at i) (H.at j))
  (red (embed (H.at i)) (embed (H.at j)))) ≡ true
preserves = refl

-- Serialize generated edges only for the independent clique checker.
vertices = c north ∷ s north ∷ s south ∷ c south ∷ c east ∷ c west ∷ s east ∷ s west ∷ []
pack : Vertex → List Vertex → Nat
pack x [] = 0
pack x (y ∷ ys) = (ifRed (red x y)) + (r + r) where
  r = pack x ys
  ifRed : Bool → Nat
  ifRed true = 1
  ifRed false = 0
rows : List Vertex → K.Rows
rows [] = []
rows (x ∷ xs) = pack x vertices ∷ rows xs
legal : K.stage 8 3 4 (rows vertices) ≡ true
legal = refl
