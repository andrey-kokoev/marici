{-# OPTIONS --safe --cubical #-}
module PGAGridFiltration where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; suc)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (Level; one; two; three; four)

level : Nat → Level
level 0 = one
level 1 = two
level 2 = three
level _ = four

-- One live bit per generated point. No entry stores a path or a parent.
data Mask {X : Set} : List X → Set where
  nil : Mask []
  bit : ∀ {x xs} → Bool → Mask xs → Mask (x ∷ xs)

-- Sublist evidence preserves order (and hence the names of live sites).
data Sub {X : Set} : List X → List X → Set where
  empty : Sub [] []
  keep : ∀ {x xs ys} → Sub xs ys → Sub (x ∷ xs) (x ∷ ys)
  skip : ∀ {x xs ys} → Sub xs ys → Sub xs (x ∷ ys)

live : ∀ {X : Set} {xs : List X} → Mask xs → List X
live nil = []
live (bit {x} true bs) = x ∷ live bs
live (bit false bs) = live bs

module Run {X : Set} (carrier : List X) (member : Level → Level → X → Bool) where
  flags : Level → Level → (xs : List X) → Mask xs
  flags i j [] = nil
  flags i j (x ∷ xs) = bit (member i j x) (flags i j xs)
  cell : Nat → Nat → Mask carrier
  cell = λ i j → flags (level i) (level j) carrier

  change : Bool → Bool → Bool → Bool
  change false false a = a
  change true true a = a
  change false true false = true
  change false true true = false
  change true false false = true
  change true false true = false
  next : ∀ a b → change a b a ≡ b
  next false false = refl
  next false true = refl
  next true false = refl
  next true true = refl

  move : ∀ {xs : List X} → Mask xs → Mask xs → Mask xs → Mask xs
  move nil nil nil = nil
  move (bit a as) (bit b bs) (bit c cs) = bit (change a b c) (move as bs cs)
  exact : ∀ {xs : List X} (a b : Mask xs) → move a b a ≡ b
  exact nil nil = refl
  exact (bit a as) (bit b bs) rewrite next a b | exact as bs = refl

  up down : ∀ {i j} → Path i j → Mask carrier → Mask carrier
  up start m = m
  up (east {i} {j} p) m = move (cell i j) (cell (suc i) j) (up p m)
  up (north {i} {j} p) m = move (cell i j) (cell i (suc j)) (up p m)
  down start m = m
  down (east {i} {j} p) m = down p (move (cell (suc i) j) (cell i j) m)
  down (north {i} {j} p) m = down p (move (cell i (suc j)) (cell i j) m)
  reached : ∀ {i j} (p : Path i j) → up p (cell 0 0) ≡ cell i j
  reached start = refl
  reached (east {i} {j} p) rewrite reached p = exact (cell i j) (cell (suc i) j)
  reached (north {i} {j} p) rewrite reached p = exact (cell i j) (cell i (suc j))
  back : ∀ {i j} (p : Path i j) → down p (cell i j) ≡ cell 0 0
  back start = refl
  back (east {i} {j} p) rewrite exact (cell (suc i) j) (cell i j) = back p
  back (north {i} {j} p) rewrite exact (cell i (suc j)) (cell i j) = back p
  tour : ∀ {i j} → Path i j → Mask carrier → Mask carrier
  tour p m = down p (up p m)
  once : ∀ {i j} (p : Path i j) → tour p (cell 0 0) ≡ cell 0 0
  once p rewrite reached p = back p
  twice : (p q : Path 3 3) → tour q (tour p (cell 0 0)) ≡ cell 0 0
  twice p q rewrite once p = once q

  retained : ∀ i j k l → (∀ x → member i j x ≡ true → member k l x ≡ true) →
             (xs : List X) → Sub (live (flags i j xs)) (live (flags k l xs))
  retained i j k l inc [] = empty
  retained i j k l inc (x ∷ xs) with member i j x | member k l x | inc x
  ... | false | false | _ = retained i j k l inc xs
  ... | false | true | _ = skip (retained i j k l inc xs)
  ... | true | true | _ = keep (retained i j k l inc xs)
  ... | true | false | bad with bad refl
  ...   | ()
