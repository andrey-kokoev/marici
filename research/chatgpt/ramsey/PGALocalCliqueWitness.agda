{-# OPTIONS --safe --cubical #-}
module PGALocalCliqueWitness where

-- Proof interface to the independent audit. Not a move input.
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane)
import PGAObservedGrid as Audit
import PGAInheritedRelation as I
open import ReflectedPGACarrier using (or)

module Cert (π : Plane) where
  module A = Audit.Test π
  open Plane π using (Point)
  data Sub : List Point → List Point → Set where
    nil : ∀ {xs} → Sub [] xs
    take : ∀ {x us xs} → Sub us xs → Sub (x ∷ us) (x ∷ xs)
    pass : ∀ {x us xs} → Sub us xs → Sub us (x ∷ xs)
  data Every (f : Point → Bool) : List Point → Set where
    end : Every f []
    yes : ∀ {x xs} → f x ≡ true → Every f xs → Every f (x ∷ xs)
  select : ∀ f {us xs} → Every f us → Sub us xs → Sub us (A.vertices f xs)
  select f end nil = nil
  select f (yes ok more) (take sub) rewrite ok = take (select f more sub)
  select f ok (pass {x} sub) with f x
  ... | true = pass (select f ok sub)
  ... | false = select f ok sub
  data Face (c : I.Evidence) (e : A.W.Rel) : Nat → List Point → Set where
    empty : Face c e zero []
    add : ∀ {n x xs} → Every (λ y → I.sameE (e x y) c) xs → Face c e n xs → Face c e (suc n) (x ∷ xs)
  rightTrue : ∀ b {a} → a ≡ true → or b a ≡ true
  rightTrue true h = refl
  rightTrue false h = h
  sound : ∀ n {c e us xs} → Face c e n us → Sub us xs → A.clique n c e xs ≡ true
  sound zero _ _ = refl
  sound (suc n) {c} {e} (add {x = x} contacts face) = scan where
    scan : ∀ {xs} → Sub (x ∷ _) xs → A.clique (suc n) c e xs ≡ true
    scan (take sub) rewrite sound n face (select (λ y → I.sameE (e x y) c) contacts sub) = refl
    scan (pass sub) = rightTrue _ (scan sub)
