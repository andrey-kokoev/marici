{-# OPTIONS --cubical --safe #-}
module DetourTourRecovery where

import PairForwardSeed as P
import SewnCornerSpoke as S
import MarkedRimPanel as M
import TipBankContinuation as T
import OpenedTourObstruction as O
import OpenedBoundaryBank as B
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open S using (Site)

-- A rooted cyclic itinerary; no indices or supplied offsets. On an odd
-- ring, following every second link reads the alternate sites first,
-- then the intervening sites. On an even ring that shortcut splits.
evens odds : List Site → List Site
evens [] = []
evens (x ∷ xs) = x ∷ odds xs
odds [] = []
odds (x ∷ xs) = evens xs
square : List Site → List Site
square xs = evens xs B.++ odds xs
odd : List Site → Bool
odd [] = false
odd (_ ∷ xs) = S.not (odd xs)
equal : List Site → List Site → Bool
equal [] [] = true
equal (x ∷ xs) (y ∷ ys) = P.and (T.eq x y) (equal xs ys)
equal _ _ = false
base = O.trace S.sites T.root T.tip

-- Fuel guards evaluation; the separate return certificate rules out a
-- truncated orbit. Equality is of whole rooted walks, not just tips.
record Orbit : Set where
  constructor out
  field turns : List (List Site); closed : Bool
turn : List Site → List Site → Orbit
turn [] xs = out [] false
turn (_ ∷ fuel) xs with equal (square xs) base
... | true = out (xs ∷ []) true
... | false with turn fuel (square xs)
...   | out ys ok = out (xs ∷ ys) ok
orbit = turn base base
returned : P.and (odd base) (Orbit.closed orbit) ≡ true
returned = refl

-- Read directed links from each cycle, including its closing link.
has : Site → Site → Site → Site → List Site → Bool
has a b start x [] = P.and (T.eq a x) (T.eq b start)
has a b start x (y ∷ ys) = P.or (P.and (T.eq a x) (T.eq b y)) (has a b start y ys)
arc : Site → Site → List Site → Bool
arc a b [] = false
arc a b (x ∷ xs) = has a b x x xs
read : Site → Site → Bool
read a b = S.not (B.every (Orbit.turns orbit) (λ xs → S.not (arc a b xs)))
recover : B.every S.sites (λ a → B.every S.sites (λ b → P.iff (read a b) (M.edge a b))) ≡ true
recover = refl

-- Independent check: each shortcut is itself a valid tip-bank detour
-- tour, not just a permutation of sites whose consecutive links are red.
forced : Site → Site → Site → Bool
forced x y z with T.At.candidates x y
... | w ∷ [] = T.eq w z
... | _ = false
triples : Site → Site → List Site → Bool
triples x y [] = true
triples x y (z ∷ zs) = P.and (forced x y z) (triples y z zs)
valid : List Site → Bool
valid (x ∷ y ∷ zs) = triples x y (zs B.++ (x ∷ y ∷ []))
valid _ = false
detours : B.every (Orbit.turns orbit) valid ≡ true
detours = refl
