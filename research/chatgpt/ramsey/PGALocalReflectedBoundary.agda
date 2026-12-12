{-# OPTIONS --safe --cubical #-}
module PGALocalReflectedBoundary where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
import Agda.Builtin.Nat
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane)
import PGALocalAntipode as AP
import PGALocalObservedHinge as Hinge
import PGALocalUniformObservationReturn as Obs
import PGAMarkedReflection as Lists using (map)

module Boundary (π : Plane) where
  open Plane π using (Point; same)
  module H = Hinge.Law π
  module L = AP.Lift π
  module D = L.D
  module W = H.W
  rev : List Point → List Point → List Point
  rev [] tail = tail
  rev (x ∷ xs) tail = rev xs (x ∷ tail)
  opposite : Bool → Bool
  opposite true = false
  opposite false = true
  read : Bool → W.State → Maybe (List Point)
  read a (W.state (W.arc r _) xs e) with H.first (opposite a) e r xs
  ... | nothing = nothing
  ... | just h = walk where
    module S = H.C.Along r h
    make : List Point → Maybe (List Point)
    make (x ∷ y ∷ rest) with same x r | same y h
    ... | true | true = just (r ∷ rev rest (h ∷ Lists.map S.mir rest))
    ... | _ | _ = nothing
    make _ = nothing
    walk = make (D.cycleOrder (H.axis a) e (S.keep [] xs))
  read _ _ = nothing
  write : Bool → W.State → Maybe W.State
  write a s@(W.state (W.arc r q) xs e) with read a s
  ... | just ring = just (W.state (W.arc r q) (xs D.++ L.fresh r ring) (L.relation r xs ring e))
  ... | nothing = nothing
  write _ _ = nothing

  module O = Obs.Return π
  module Decode = O.Decode (λ s → L.cut (W.State.sites s)) W.State.mark
  pull = Decode.pull
  kept : ∀ r xs ring e → O.Keeps xs e (L.relation r xs ring e)
  kept r xs ring e u v with W.G.has xs u
  ... | false = λ ()
  ... | true with W.G.has xs v
  ...   | false = λ ()
  ...   | true = λ _ → refl
  -- Equality of the full relation, not only agreement on its support.
  exact : ∀ m r xs ring e → W.length (L.fresh r ring) ≡ Agda.Builtin.Nat.suc (W.length xs) → O.BlankOutside xs e →
    pull (W.state m (xs D.++ L.fresh r ring) (L.relation r xs ring e)) ≡ W.state m xs e
  exact m r xs ring e size off = Decode.exact m xs e _ refl (L.cut++ xs (L.fresh r ring) size) off (kept r xs ring e)
