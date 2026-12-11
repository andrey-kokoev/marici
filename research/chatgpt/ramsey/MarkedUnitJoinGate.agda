{-# OPTIONS --cubical --safe #-}
module MarkedUnitJoinGate where

open import Agda.Builtin.Bool using (Bool; true)
open import Agda.Builtin.Nat using (Nat)
open import Agda.Builtin.Cubical.Path using (_≡_)
open import MarkedForwardCore using (Empty; Injective; Lens)
open import MarkedChain using (via44; row; bit)

data Three : Set where a b c : Three

low high : Three → Nat
low a = 0
low b = 1
low c = 7
high a = 13
high b = 14
high c = 20

-- Only the nine cross edges matter. Internal edges are unrestricted.
cross : Three → Three → Bool
cross i j = bit (row via44 (high j)) (low i)

all-cross : ∀ i j → cross i j ≡ true
all-cross a a t = true
all-cross a b t = true
all-cross a c t = true
all-cross b a t = true
all-cross b b t = true
all-cross b c t = true
all-cross c a t = true
all-cross c b t = true
all-cross c c t = true

module Gate (L : Lens) where
  open Lens L
  -- Geometric premise, NOT a postulate: a concrete lens must prove this.
  -- In Euclidean 3-space three distinct unit spheres have at most two
  -- common points (collinear distinct centers give none).
  ThreeSphereBound : Set
  ThreeSphereBound = (p q : Three → Point) → Injective p → Injective q →
                     (∀ i j → observe (p i) (q j) ≡ true) → Empty

  rejects-via44 : ThreeSphereBound → (p q : Three → Point) →
    Injective p → Injective q → (∀ i j → observe (p i) (q j) ≡ cross i j) → Empty
  rejects-via44 bound p q ip iq read = bound p q ip iq contacts
    where
    contacts : ∀ i j → observe (p i) (q j) ≡ true
    contacts a a = read a a
    contacts a b = read a b
    contacts a c = read a c
    contacts b a = read b a
    contacts b b = read b b
    contacts b c = read b c
    contacts c a = read c a
    contacts c b = read c b
    contacts c c = read c c
