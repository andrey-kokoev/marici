{-# OPTIONS --safe --cubical #-}
module PGALocalFrameEditLimit where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (module Test; two; three)
import PGALocalPathExecution as X

module Limit (π : Plane) (o t : Plane.Point π) where
  open X.Run π o t
  open G
  data Blank : W.State → Set where
    blank : ∀ m xs → Blank (W.state m xs W.blank)
  one : ∀ a {s} → Blank s → Blank (run a s)
  one seed (blank m []) = blank _ _
  one seed (blank m (_ ∷ _)) = blank _ _
  one unseed (blank m []) = blank _ _
  one unseed (blank m (_ ∷ [])) = blank _ _
  one unseed (blank m (_ ∷ _ ∷ _)) = blank _ _
  one extend (blank m []) = blank _ _
  one extend (blank m (_ ∷ [])) = blank _ _
  one extend (blank m (_ ∷ _ ∷ _)) = blank _ _
  one retract (blank m []) = blank _ _
  one retract (blank m (_ ∷ [])) = blank _ _
  one retract (blank m (_ ∷ _ ∷ [])) = blank _ _
  one retract (blank m (_ ∷ _ ∷ _ ∷ _)) = blank _ _
  many : ∀ as {s} → Blank s → Blank (execute as s)
  many [] b = b
  many (a ∷ as) b = many as (one a b)
  fails : ∀ {s} → Blank s → Test.check π two three s ≡ false
  fails (blank m []) = refl
  fails (blank m (_ ∷ [])) = refl
  fails (blank m (x ∷ y ∷ [])) with Plane.same π x y
  ... | false = refl
  ... | true = refl
  fails (blank m (_ ∷ _ ∷ _ ∷ _)) = refl
  module For (push pull : Scripts) where
    open With push pull
    reached : ∀ {i j} (p : Path i j) → Blank (up p W.start)
    reached start = blank _ _
    reached (east {j = j} p) = many (allowed j push X.E (up p W.start)) (reached p)
    reached (north {i = i} p) = many (allowed i push X.N (up p W.start)) (reached p)
    strip-fails : (p : Path 1 2) → Test.check π two three (up p W.start) ≡ false
    strip-fails p = fails (reached p)
