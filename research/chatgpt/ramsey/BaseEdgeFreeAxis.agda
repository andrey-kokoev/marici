{-# OPTIONS --cubical --safe #-}
module BaseEdgeFreeAxis where

open import Agda.Builtin.Equality
open import Agda.Builtin.Sigma
open import BaseEdgePlacement using (Empty; module Over)
open import ConeBirthHistory using (Two)

-- P is the old affine line and K the scalar line in the plane example.
-- The incidence calculation only uses two distinct levels of K.
module Lift (P K : Set) (zero one : K) (different : one ≡ zero → Empty) (a : P) where
  Space = Σ P (λ _ → K)
  embed : P → Space
  embed x = x , zero
  A = embed a
  B : Space
  B = a , one

  Base Cut : Space → Set
  Base q = fst q ≡ a
  Cut q = snd q ≡ one

  baseB : Base B
  baseB = refl
  cutB : Cut B
  cutB = refl
  meetUnique : (q : Space) → Base q → Cut q → q ≡ B
  meetUnique (_ , _) refl refl = refl

  projectLevel : ∀ {q r : Space} → q ≡ r → snd q ≡ snd r
  projectLevel refl = refl
  notOld : (x : P) → B ≡ embed x → Empty
  notOld x eq = different (projectLevel {B} {embed x} eq)
  placement : Two → Space
  placement = Over.place Space A (Over.end B (notOld a))
