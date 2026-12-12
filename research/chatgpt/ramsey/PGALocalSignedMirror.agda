{-# OPTIONS --safe --cubical #-}
module PGALocalSignedMirror where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I
import PGALocalUniformObservationReturn as Obs

module Cover (π : Plane) where
  open Plane π
  module W = Walk π
  module O = Obs.Return π
  _++_ : List Point → List Point → List Point
  [] ++ ys = ys
  (x ∷ xs) ++ ys = x ∷ (xs ++ ys)
  module Along (p q : Point) where
    mir : Point → Point
    mir = mirror (join p q)
    copies : List Point → List Point → List Point
    copies old [] = []
    copies old (x ∷ xs) with W.G.has old (mir x)
    ... | true = copies old xs
    ... | false = mir x ∷ copies old xs
    -- Return the retained representative, not the floating result of
    -- applying the mirror twice. Comparisons use projective equality.
    source : List Point → Point → Maybe Point
    source [] y = nothing
    source (x ∷ xs) y with same (mir x) y
    ... | true = just x
    ... | false = source xs y
    opposite : I.Evidence → I.Evidence
    opposite (I.ev r b) = I.ev b r
    cross : I.Evidence → W.Rel → Point → Point → I.Evidence
    cross axis old u v with same u v | same (mir u) u
    ... | true | _ = axis
    ... | false | true = old u v
    ... | false | false = opposite (old u v)
    paint : I.Evidence → List Point → W.Rel → W.Rel
    paint axis xs old u v with W.G.has xs u | W.G.has xs v
    ... | true | true = old u v
    ... | true | false with source xs v
    ...   | just y = cross axis old u y
    ...   | nothing = I.missing
    paint axis xs old u v | false | true with source xs u
    ...   | just x = cross axis old v x
    ...   | nothing = I.missing
    paint axis xs old u v | false | false with source xs u | source xs v | same u v
    ... | just x | just y | false = old x y
    ... | _ | _ | _ = I.missing
    keep : List Point → List Point → List Point
    keep seen [] = []
    keep seen (x ∷ xs) with W.G.has seen (mir x)
    ... | true = keep seen xs
    ... | false = x ∷ keep (x ∷ seen) xs
  push : Bool → W.State → Maybe W.State
  push a (W.state m@(W.arc p q) xs old) = just (W.state m (xs ++ A.copies xs xs) (A.paint color xs old)) where
    module A = Along p q
    color = ifAxis a where
      ifAxis : Bool → I.Evidence
      ifAxis true = I.yes
      ifAxis false = I.no
  push _ _ = nothing
  pull : W.State → Maybe W.State
  pull (W.state m@(W.arc p q) xs e) = just (W.state m kept (O.erase kept e)) where
    kept = Along.keep p q [] xs
  pull _ = nothing
