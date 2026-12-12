{-# OPTIONS --safe --cubical #-}
module PGAObserved34Step where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import PGAAbstractJourney using (Plane; module Walk)
import PGAObservedGrid as Grid
import PGAInheritedRelation as I
import PGAFrameAscentCheck as Ref
open import ReflectedPGACarrier using (and; or)

-- Local construction only. Use the eight-cycle with its four opposite
-- chords from ramsey_34_six_element_extension_lemma.md. In cycle order
-- the old pentagon occupies positions 0..4. Only new pairs get colors.
module Edge (π : Plane) where
  module W = Walk π
  open Plane π
  open W.State
  grow : W.State → Maybe W.State
  grow (W.state (W.arc p q) (i ∷ j ∷ r ∷ s ∷ a ∷ []) e) = just (W.state (W.arc p q) (i ∷ j ∷ r ∷ s ∷ a ∷ b ∷ c ∷ d ∷ []) relation) where
    image = mirror (join p q)
    b = image a
    c = image s
    d = image r
    links : Point → Point → Bool
    links x y = or (and (same x b) (or (same y a) (or (same y j) (same y c)))) (or (and (same x c) (or (same y r) (same y d))) (and (same x d) (or (same y i) (same y s))))
    new : Point → Bool
    new x = or (same x b) (or (same x c) (same x d))
    relation : W.Rel
    relation x y with and (and (W.G.has support x) (W.G.has support y)) (or (new x) (new y)) | same x y
      where support = i ∷ j ∷ r ∷ s ∷ a ∷ b ∷ c ∷ d ∷ []
    ... | false | _ = e x y
    ... | true | true = I.missing
    ... | true | false with or (links x y) (links y x)
    ...   | true = I.yes
    ...   | false = I.no
  grow _ = nothing
  -- Rebuild the polygon relation from the retained mark and five sites.
  cut : W.State → Maybe W.State
  cut (W.state (W.arc p q) (i ∷ j ∷ r ∷ s ∷ a ∷ b ∷ c ∷ d ∷ []) _) = just (W.state (W.arc p q) (i ∷ j ∷ r ∷ s ∷ a ∷ []) (W.polygonRelation p q (r ∷ s ∷ a ∷ []) (W.segmentRel p q)))
  cut _ = nothing

module E = Edge Ref.chart
module T = Grid.Test Ref.chart
module W = Walk Ref.chart
unbox : Maybe W.State → W.State
unbox nothing = W.start
unbox (just s) = s
source = unbox (Ref.F.bind Ref.F.up (Ref.F.bind Ref.F.up (Ref.F.up W.start)))
lifted = E.grow source
source-ok : T.check Grid.three Grid.three source ≡ true
source-ok = refl
target-ok : T.check Grid.three Grid.four (unbox lifted) ≡ true
target-ok = refl
return-ok : E.cut (unbox lifted) ≡ just source
return-ok = refl
