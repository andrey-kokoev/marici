{-# OPTIONS --safe --cubical #-}
module PGAFrameAscentLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney
import PGAFrameReturnLaw as Law

module Generic (π : Plane) (p q : Plane.Point π) (h : Bool)
  (makeRest : Plane.Point π → Plane.Point π → List (Plane.Point π))
  (pentRel topRel : Plane.Point π → Plane.Point π → List (Plane.Point π) → Walk.Rel π → Walk.Rel π) where
  open Plane π
  open Walk π
  open Steps p q makeRest pentRel topRel
  open Law.Generic π p q h makeRest pentRel topRel

  -- Keep the computed relation, but do not inspect it to prove site recovery.
  data At (zs : List Point) : Maybe State → Set where
    at : ∀ {r} → At zs (just (state (arc p q) zs r))

  segment : same p p ≡ true → same p q ≡ false → At seg (up (state bare (p ∷ []) blank))
  segment a b rewrite a | b = at

  polygon : ∀ zs {s} → At zs s → marked p q zs ≡ true → inside seg zs ≡ true → At poly (bind up s)
  polygon zs at a b rewrite a | b = at

  reflected : ∀ zs {s} → At zs s → marked p q zs ≡ true → inside seg zs ≡ false → read p q zs ≡ just rest → inside poly zs ≡ true → At xs (bind up s)
  reflected zs at a b c d rewrite a | b | c | d = at

  module Journey (laws : Local) where
    open Local laws
    open Law.Generic.Proof π p q h makeRest pentRel topRel laws using (begin; descend)
    peak : At xs (four up begin)
    peak = reflected poly (polygon seg (segment self distinct) ms ss) mp sp rp pp

    return-from : ∀ {s} → At xs s → four down s ≡ begin
    return-from (at {r}) = descend r
    return1 : tour begin ≡ begin
    return1 = return-from peak
    double : tour (tour begin) ≡ begin
    double rewrite return1 = return1
    restores : four up (tour (tour begin)) ≡ four up begin
    restores rewrite double = refl

module Theorem (π : Plane) (p q : Plane.Point π) (h : Bool) = Generic π p q h (Walk.polygonRest π h) (Walk.polygonRelation π) (Walk.reflectedRelation π)
