{-# OPTIONS --safe --cubical #-}
module PGALocalVoronoiRow where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I
import PGALocalUniformObservationReturn as Obs

module Row (π : Plane) (p q : Plane.Point π) where
  open Plane π
  module W = Walk π
  module O = Obs.Return π
  flip : Bool → Bool
  flip true = false
  flip false = true
  bit : Bool → I.Evidence
  bit true = I.yes
  bit false = I.no
  half : Point → Point → Point
  half o x = turn true o (turn true o x)
  offset : Bool → Point → Point
  offset h = λ x → half (midpoint p (turn h p q)) (half p x)
  samples : Bool → Point → Point → List Point → List Point
  samples h l r ts = offset h l ∷ offset h (midpoint l r) ∷ offset h r ∷ r ∷ ts
  emit : Bool → W.Rel → Point → List Point → Maybe (List Point)
  emit a e l [] = just []
  emit a e l (r ∷ rs) with e l r | emit a e r rs
  ... | I.ev true false | just ts = just (samples a l r ts)
  ... | I.ev false true | just ts = just (samples (flip a) l r ts)
  ... | _ | _ = nothing
  all any : (Point → Bool) → List Point → Bool
  all f [] = true
  all f (s ∷ ss) with f s
  ... | false = false
  ... | true = all f ss
  any f [] = false
  any f (s ∷ ss) with f s
  ... | true = true
  ... | false = any f ss
  owner : List Point → Point → Point → Bool
  owner old u x = all (λ s → flip (closer u s x)) old
  ownerTest : Point → Point → Point → Bool
  ownerTest u x s with same x s
  ... | true = true
  ... | false = closer u x s
  only : List Point → Point → Point → Bool
  only old u x = all (ownerTest u x) old
  common : List Point → Point → Point → Bool
  common old u v = any ok old where
    ok : Point → Bool
    ok s with owner old u s
    ... | true = owner old v s
    ... | false = false
  tint : Bool → Bool → I.Evidence
  tint c true = bit c
  tint c false = bit (flip c)
  paint : Bool → List Point → List Point → W.Rel → W.Rel
  paint c old xs e u v with W.G.has old u | W.G.has old v
  ... | true | true = e u v
  ... | hu | hv with W.G.has xs u | W.G.has xs v | same u v
  ...   | true | true | false = new hu hv where
    new : Bool → Bool → I.Evidence
    new true _ = tint c (only old v u)
    new _ true = tint c (only old u v)
    new _ _ = tint c (common old u v)
  ...   | _ | _ | _ = I.missing
  kept : ∀ c old xs e → O.Keeps old e (paint c old xs e)
  kept c old xs e u v with W.G.has old u
  ... | false = λ ()
  ... | true with W.G.has old v
  ...   | false = λ ()
  ...   | true = λ _ → refl
  push : Bool → W.State → Maybe W.State
  push a (W.state m@(W.arc i j) old@(l ∷ rs) e) with e i j | emit a e l rs
  ... | I.ev true false | just ts = just (W.state m (l ∷ ts) (paint true old (l ∷ ts) e))
  ... | I.ev false true | just ts = just (W.state m (l ∷ ts) (paint false old (l ∷ ts) e))
  ... | _ | _ = nothing
  push _ _ = nothing
  cut : List Point → List Point
  cut (_ ∷ _ ∷ _ ∷ r ∷ rs) = r ∷ cut rs
  cut _ = []
  retain : List Point → List Point
  retain [] = []
  retain (l ∷ rs) = l ∷ cut rs
  pull : W.State → W.State
  pull (W.state m xs e) = W.state m (retain xs) (O.erase (retain xs) e)
