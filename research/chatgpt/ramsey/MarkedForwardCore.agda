{-# OPTIONS --cubical --safe #-}
module MarkedForwardCore where

open import Agda.Builtin.Bool using (Bool; true; false)
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
open import Agda.Builtin.Cubical.Path using (_≡_)

data Empty : Set where

data Next (A : Set) : Set where
  fz : Next A
  fs : A → Next A

Fin : Nat → Set
Fin zero = Empty
Fin (suc n) = Next (Fin n)

Injective : ∀ {A B : Set} → (A → B) → Set
Injective f = ∀ {x y} → f x ≡ f y → x ≡ y

record System (n : Nat) : Set where
  field
    sign : Fin n → Fin n → Bool
    symmetric : ∀ i j → sign i j ≡ sign j i
open System

CliqueFree : ∀ {n} → System n → Bool → (k : Nat) → Set
CliqueFree G s k = (f : Fin k → _) → Injective f →
  ((i j : Fin k) → (i ≡ j → Empty) → sign G (f i) (f j) ≡ s) → Empty

record Legal {n} (G : System n) (a b : Nat) : Set where
  field no-first : CliqueFree G true a
        no-second : CliqueFree G false b

-- Minimal observation interface. Laws of any specific PGA model must be
-- proved separately. No operation here produces roles or a Ramsey extension.
record Lens : Set₁ where
  field Point : Set
        observe : Point → Point → Bool
        swap : ∀ x y → observe x y ≡ observe y x

module Decode (L : Lens) where
  open Lens L
  system : ∀ {n} → (Fin n → Point) → System n
  sign (system p) i j = observe (p i) (p j)
  symmetric (system p) i j = swap (p i) (p j)

  -- New labels first internally, old labels embedded by keep.
  keep : ∀ k {n} → Fin n → Fin (k + n)
  keep zero i = i
  keep (suc k) i = fs (keep k i)

  apply : ∀ {k n} → (Fin k → Point) → (Fin n → Point) → Fin (k + n) → Point
  apply {zero} news old i = old i
  apply {suc k} news old fz = news fz
  apply {suc k} news old (fs i) = apply (λ j → news (fs j)) old i

  retained : ∀ {n} k (news : Fin k → Point) (old : Fin n → Point) i →
             apply news old (keep k i) ≡ old i
  retained zero news old i t = old i
  retained (suc k) news old i = retained k (λ j → news (fs j)) old i

  induced : ∀ {n} k (news : Fin k → Point) (old : Fin n → Point) i j →
    sign (system (apply news old)) (keep k i) (keep k j) ≡ sign (system old) i j
  induced k news old i j t = observe (retained k news old i t) (retained k news old j t)
