{-# OPTIONS --safe --cubical #-}
module PGALocalObservedSplit where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I

module Split (π : Plane) where
  open Plane π
  module W = Walk π
  record Step : Set where
    constructor to
    field active : Bool
          end : Point
  -- This list is read from the live function. It is not part of W.State.
  scan : Bool → W.Rel → Point → List Point → Maybe (List Step)
  scan hand e l [] = just []
  scan hand e l (r ∷ rs) with e l r | scan hand e r rs
  ... | I.ev true false | just rest = just (to hand r ∷ rest)
  ... | I.ev false true | just rest = just (to (not hand) r ∷ rest) where
    not : Bool → Bool
    not true = false
    not false = true
  ... | _ | _ = nothing

  bend : Bool → Point → List Step → List Step
  bend h l [] = []
  bend h l (to false r ∷ xs) = to false r ∷ bend h r xs
  bend h l (to true r ∷ xs) = to true (turn h (midpoint l r) l) ∷ to false r ∷ bend h r xs

  unbend : List Step → Maybe (List Step)
  cons : Step → Maybe (List Step) → Maybe (List Step)
  cons s nothing = nothing
  cons s (just xs) = just (s ∷ xs)
  unbend [] = just []
  unbend (to false r ∷ xs) = cons (to false r) (unbend xs)
  unbend (to true _ ∷ to false r ∷ xs) = cons (to true r) (unbend xs)
  unbend _ = nothing

  exact : ∀ h l xs → unbend (bend h l xs) ≡ just xs
  exact h l [] = refl
  exact h l (to false r ∷ xs) rewrite exact h r xs = refl
  exact h l (to true r ∷ xs) rewrite exact h r xs = refl

  ends : List Step → List Point
  ends [] = []
  ends (to _ r ∷ xs) = r ∷ ends xs
  extend : Bool → W.State → Maybe (List Point)
  extend h (W.state (W.arc _ _) (l ∷ rs) e) with scan h e l rs
  ... | nothing = nothing
  ... | just xs = just (l ∷ ends (bend h l xs))
  extend _ _ = nothing
