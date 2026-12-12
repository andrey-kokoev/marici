{-# OPTIONS --safe --cubical #-}
module PGALocalStrip where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; suc; zero)
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)
open import PGAMonotoneGridJourney using (Path; start; east; north)
import PGAInheritedRelation as I
open import ReflectedPGACarrier using (and)

-- Increment counts, not absolute levels. A strip with a forbidden
-- monochromatic pair has forced colors. Its other bound fixes its size.
data Strip : Set where
  strip : Nat → I.Evidence → Strip
bounds : Nat → Nat → Maybe Strip
bounds zero _ = just (strip 0 I.missing)
bounds _ zero = just (strip 0 I.missing)
bounds (suc zero) j = just (strip j I.no)
bounds i (suc zero) = just (strip i I.yes)
bounds _ _ = nothing

module Local (π : Plane) (origin tip : Plane.Point π) (hand : Bool) where
  open Plane π
  module W = Walk π
  open W.State
  -- Append at the live end. The two marks seed the first segment.
  extend : List Point → List Point
  extend [] = origin ∷ []
  extend (x ∷ []) = x ∷ tip ∷ []
  extend (x ∷ y ∷ []) = x ∷ y ∷ turn hand y x ∷ []
  extend (x ∷ y ∷ z ∷ zs) = x ∷ extend (y ∷ z ∷ zs)
  -- Consume one unit of budget per live site. Keep the prefix on a cut.
  resize : Nat → List Point → List Point
  resize n xs = fit n xs [] where
    append : List Point → Point → List Point
    append [] x = x ∷ []
    append (a ∷ as) x = a ∷ append as x
    fit : Nat → List Point → List Point → List Point
    fit zero _ acc = acc
    fit (suc n) [] acc = fit n [] (extend acc)
    fit (suc n) (x ∷ xs) acc = fit n xs (append acc x)
  observe : List Point → I.Evidence → W.Rel
  observe xs c x y with same x y | and (W.G.has xs x) (W.G.has xs y)
  ... | false | true = c
  ... | _ | _ = I.missing
  pack : List Point → I.Evidence → W.State
  pack [] _ = W.start
  pack (x ∷ []) _ = W.state W.bare (x ∷ []) W.blank
  pack xs@(x ∷ y ∷ _) c = W.state (W.arc x y) xs (observe xs c)
  -- No access to a peak or to prescribed site lists. The caller supplies
  -- the target bounds; they supply only a count and the forced pair color.
  step : Nat → Nat → Maybe W.State → Maybe W.State
  step i j nothing = nothing
  step i j (just t) with bounds i j
  ... | nothing = nothing
  ... | just (strip n c) = just (pack (resize n (sites t)) c)
  up down : ∀ {i j} → Path i j → Maybe W.State → Maybe W.State
  up start t = t
  up (east {i} {j} p) t = step (suc i) j (up p t)
  up (north {i} {j} p) t = step i (suc j) (up p t)
  down start t = t
  down (east {i} {j} p) t = down p (step i j t)
  down (north {i} {j} p) t = down p (step i j t)
  tour : ∀ {i j} → Path i j → Maybe W.State → Maybe W.State
  tour p t = down p (up p t)
