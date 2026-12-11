{-# OPTIONS --safe --cubical #-}
module PGAFrameReturnLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney
import PGAMarkedReflection as L


-- Local tests on the generated point lists. No premise mentions up, down,
-- tour, the pair relation, or an inverse supplied by the caller.
module Generic (π : Plane) (p q : Plane.Point π) (h : Bool)
  (makeRest : Plane.Point π → Plane.Point π → List (Plane.Point π))
  (pentRel topRel : Plane.Point π → Plane.Point π → List (Plane.Point π) → Walk.Rel π → Walk.Rel π) where
  open Plane π
  open Walk π
  open Steps p q makeRest pentRel topRel
  seg = p ∷ q ∷ []
  near = turn h p q
  far = turn (flipHand h) q p where
    open import PGAPartnerClosure renaming (not to flipHand)
  rest = makeRest p q
  poly = p ∷ q ∷ rest
  xs = unique (images poly (G.lines q (G.close rest p)))
  inside : List Point → List Point → Bool
  inside = λ allowed sites → L.all (G.has allowed) sites
  record Local : Set where
    field
      self : same p p ≡ true
      distinct : same p q ≡ false
      ms : marked p q seg ≡ true
      ss : inside seg seg ≡ true
      mp : marked p q poly ≡ true
      sp : inside seg poly ≡ false
      rp : read p q poly ≡ just rest
      pp : inside poly poly ≡ true
      mx : marked p q xs ≡ true
      sx : inside seg xs ≡ false
      rx : read p q xs ≡ just rest
      px : inside poly xs ≡ false
  module Proof (laws : Local) where
    open Local laws
    begin = just start
    -- Descending discards relation values only as specified by Frame.down.
    downX : ∀ zs rest′ r → marked p q zs ≡ true → inside seg zs ≡ false → read p q zs ≡ just rest′ → inside (p ∷ q ∷ rest′) zs ≡ false → down (state (arc p q) zs r) ≡ just (state (arc p q) (p ∷ q ∷ rest′) (restrict (p ∷ q ∷ rest′) r))
    downX zs rest′ r a b c d with marked p q zs | a
    ... | true | refl with L.all (G.has (p ∷ q ∷ [])) zs | b
    ...   | false | refl with read p q zs | c
    ...     | just rr | refl with L.all (G.has (p ∷ q ∷ rr)) zs | d
    ...       | false | refl = refl
    downP : ∀ zs rest′ r → marked p q zs ≡ true → inside seg zs ≡ false → read p q zs ≡ just rest′ → inside (p ∷ q ∷ rest′) zs ≡ true → down (state (arc p q) zs r) ≡ just (state (arc p q) seg (restrict seg r))
    downP zs rest′ r a b c d with marked p q zs | a
    ... | true | refl with L.all (G.has (p ∷ q ∷ [])) zs | b
    ...   | false | refl with read p q zs | c
    ...     | just rr | refl with L.all (G.has (p ∷ q ∷ rr)) zs | d
    ...       | true | refl = refl
    downS : ∀ zs r → marked p q zs ≡ true → inside seg zs ≡ true → down (state (arc p q) zs r) ≡ just (state bare (p ∷ []) blank)
    downS zs r a b with marked p q zs | a
    ... | true | refl with L.all (G.has (p ∷ q ∷ [])) zs | b
    ...   | true | refl = refl
    descend : (r : Rel) → four down (just (state (arc p q) xs r)) ≡ begin
    descend r rewrite downX xs rest r mx sx rx px | downP poly rest (restrict poly r) mp sp rp pp | downS seg (restrict seg (restrict poly r)) ms ss = refl
    module FromPeak (r : Rel) (peak : four up begin ≡ just (state (arc p q) xs r)) where
      follow : ∀ (f : Maybe State → Maybe State) x y z → x ≡ y → f y ≡ z → f x ≡ z
      follow f x .x z refl step = step
      return1 : tour begin ≡ begin
      return1 = follow (four down) (four up begin) (just (state (arc p q) xs r)) begin peak (descend r)
      double : tour (tour begin) ≡ begin
      double = follow tour (tour begin) begin begin return1 return1
      restores : four up (tour (tour begin)) ≡ four up begin
      restores = follow (four up) (tour (tour begin)) begin (four up begin) double refl

module Theorem (π : Plane) (p q : Plane.Point π) (h : Bool) = Generic π p q h (Walk.polygonRest π h) (Walk.polygonRelation π) (Walk.reflectedRelation π)
