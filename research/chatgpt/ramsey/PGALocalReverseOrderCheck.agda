{-# OPTIONS --safe --cubical #-}
module PGALocalReverseOrderCheck where

open import PGAAbstractJourney using (Plane)
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import PGALocalReverseGate as R

module Check (π : Plane) (origin tip : Plane.Point π) where
  open R.Gate π origin tip
  data Empty : Set where
  f = seed ∷ extend ∷ []
  right = retract ∷ unseed ∷ []
  wrong = unseed ∷ retract ∷ []
  accepted : Trace f right W.start
  accepted = step empty (step single end)
  -- The two forward edits do not commute, even if the marks coincide.
  noncommute : execute f W.start ≡ execute (extend ∷ seed ∷ []) W.start → Empty
  noncommute ()
  -- Wrong reverse leaves the first site behind; no Trace can certify it.
  rejected : execute wrong (execute f W.start) ≡ W.start → Empty
  rejected ()
  no-certificate : Trace f wrong W.start → Empty
  no-certificate t = rejected (exact t)
