{-# OPTIONS --cubical --safe #-}
module ConeHistorySeventeen where

import ConeHistoryEight as E
import ConeBirthHistory as H
import PairForwardSeed as P
import PentagonForwardMark as M
import MarkedChain as K
open import Agda.Builtin.Nat using (Nat; suc; zero; _+_; _*_; _-_; _==_; mod-helper)
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List

-- Paley chart: pole zero, and four sectors in powers of 12 modulo 17.
m : Nat → Nat
m x = mod-helper 0 16 x 16
pow : Nat → Nat
pow zero = 1
pow (suc n) = m (12 * pow n)
sector : M.Direction → Nat
sector M.north = 0
sector M.east = 4
sector M.south = 8
sector M.west = 12
place : E.Vertex → Nat
place (E.c i) = pow (sector i)
place (E.s i) = pow (suc (sector i))

-- Euler criterion by three modular squarings, not a residue search.
sq : Nat → Nat
sq x = m (x * x)
red : Nat → Nat → Bool
red x y = sq (sq (sq (m ((17 + x) - y)))) == 16
all : ∀ {X : Set} → (X → Bool) → List X → Bool
all f [] = true
all f (x ∷ xs) = f x K.and all f xs
extends : all (λ x → all (λ y → K.same (E.red x y) (red (place x) (place y))) E.vertices) E.vertices ≡ true
extends = refl

separate : ∀ {X : Set} → (X → Nat) → List X → Bool
separate f [] = true
separate f (x ∷ xs) = all (λ y → K.same false (f x == f y)) xs K.and separate f xs
noCollapse : separate place E.vertices ≡ true
noCollapse = refl

direct : H.Five → Nat
direct v = place (E.embed v)
fiveSigns : P.all (λ i → P.all λ j → P.iff (H.sign (H.at i) (H.at j))
  (red (direct (H.at i)) (direct (H.at j)))) ≡ true
fiveSigns = refl

neighbors : Bool → Nat → List Nat → List Nat
neighbors b v [] = []
neighbors b v (x ∷ xs) with K.same b (red v x)
... | true = x ∷ neighbors b v xs
... | false = neighbors b v xs
free : Bool → Nat → List Nat → Bool
free b zero xs = false
free b (suc n) [] = true
free b (suc n) (v ∷ vs) = free b n (neighbors b v vs) K.and free b (suc n) vs
legal : (free true 4 (K.desc 17) K.and free false 4 (K.desc 17)) ≡ true
legal = refl
