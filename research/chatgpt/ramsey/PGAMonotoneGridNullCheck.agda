{-# OPTIONS --safe --cubical #-}
module PGAMonotoneGridNullCheck where

open import Agda.Builtin.Equality
open import Agda.Builtin.List using ([])
open import Agda.Builtin.Unit using (⊤; tt)
open import PGAAbstractJourney using (Plane; module Walk)
import PGAMonotoneGridJourney as J

-- A negative control for the interface, not a geometric construction.
module Check (π : Plane) where
  module G = J.Grid π
  module W = Walk π
  idle : G.Moves
  idle = record
    { Valid = λ _ _ _ → ⊤ ; seed = tt
    ; E = λ _ _ s → s ; N = λ _ _ s → s
    ; undoE = λ _ _ s → s ; undoN = λ _ _ s → s
    ; stepE = λ _ → tt ; stepN = λ _ → tt
    ; cutE = λ _ → refl ; cutN = λ _ → refl }
  module Run = G.Run idle

  unchanged : ∀ {i j} (p : J.Path i j) → Run.up p W.start ≡ W.start
  unchanged J.start = refl
  unchanged (J.east p) = unchanged p
  unchanged (J.north p) = unchanged p

  empty-peak : (p : J.Path 3 3) → W.State.sites (Run.up p W.start) ≡ []
  empty-peak p rewrite unchanged p = refl
