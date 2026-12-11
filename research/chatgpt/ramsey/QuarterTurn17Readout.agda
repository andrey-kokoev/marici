{-# OPTIONS --cubical --safe #-}
module QuarterTurn17Readout where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; _+_; _-_; _*_; _==_)
open import Agda.Builtin.List
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import PairForwardSeed as P
import ConeHistorySeventeen as H

-- Reference comparison only. This module uses a fitted modular coloring;
-- it does not derive the coloring from PGA or certify a geometric move.
-- Four radial orbits in the marked-midpoint frame. A positive quarter-turn
-- advances one place within each row. Entries at the row origins are fitted.
data Orbit : Set where q r s a : Orbit
base : Orbit → Nat
base q = 1
base r = 2
base s = 11
base a = 12
turn : Nat → Nat
turn x = H.m (4 * x)
row : Nat → List Nat
row x = x ∷ turn x ∷ turn (turn x) ∷ turn (turn (turn x)) ∷ []
open import OpenedBoundaryBank using (_++_)
labels = 0 ∷ (row (base q) ++ (row (base r) ++ (row (base s) ++ row (base a))))
red : Nat → Nat → Bool
red x y = H.sq (H.sq (H.sq (H.m ((17 + x) - y)))) == 1
-- Explicit correspondence in the serialization order of the actual output.
chart = 3 ∷ 16 ∷ 7 ∷ 11 ∷ 12 ∷ 1 ∷ 5 ∷ 2 ∷ 4 ∷ 8 ∷ 15 ∷ 10 ∷ 13 ∷ 14 ∷ 9 ∷ 0 ∷ 6 ∷ []
-- Fail on unequal lengths. Do not silently truncate a correspondence.
lock : ∀ {A B : Set} → (A → B → Bool) → List A → List B → Bool
lock f [] [] = true
lock f (x ∷ xs) (y ∷ ys) = P.and (f x y) (lock f xs ys)
lock _ _ _ = false
module G = J.Graph R.peak
edges : lock (λ x i → lock (λ y j → P.iff (G.edge x y) (red i j)) G.sites chart) G.sites chart ≡ true
edges = refl
member : Nat → List Nat → Bool
member _ [] = false
member x (y ∷ ys) = P.or (x == y) (member x ys)
bijection : P.and (H.separate (λ x → x) labels) (P.and (H.separate (λ x → x) chart) (H.all (λ x → member x labels) chart)) ≡ true
bijection = refl
marks : Bool
marks with G.mark
... | J.bare = false
... | J.arc u v = lock (λ x i → P.and (P.iff (G.eq u x) (i == 16)) (P.iff (G.eq v x) (i == 1))) G.sites chart
markOK : marks ≡ true
markOK = refl
pent : P.Pos → Nat
pent P.p0 = turn (turn (base q))
pent P.p1 = base q
pent P.p2 = base r
pent P.p3 = base s
pent P.p4 = base a
retains : P.all (λ i → P.all (λ j → P.iff (P.edge (P.at i) (P.at j)) (red (pent i) (pent j)))) ≡ true
retains = refl
move : R.up R.birthPent ≡ J.to R.peak
move = refl
