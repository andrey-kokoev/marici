{-# OPTIONS --safe --cubical #-}
module PGAActualPeakLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney
import PGAMarkedReflection as M
import PGAInheritedRelation as I

polygonChoice : ∀ {X Z : Set} {a b} (z : Maybe Z) ok (s : X) f → a ≡ true → b ≡ true → selectUp a b z ok s f ≡ just s
polygonChoice z ok s f refl refl = refl
peakChoice : ∀ {X Z : Set} {a b} (z : Maybe Z) ok (s : X) f rr → a ≡ true → b ≡ false → z ≡ just rr → ok rr ≡ true → selectUp a b z ok s f ≡ just (f rr)
peakChoice .(just rr) ok s f rr refl refl refl e rewrite e = refl

-- Keep the polygon tail abstract here. Specializing it first would ask the
-- type checker to normalize closure over five symbolic points.
module Steps (π : Plane) (p q : Plane.Point π) (makeRest : Plane.Point π → Plane.Point π → List (Plane.Point π))
  (pentRel topRel : Plane.Point π → Plane.Point π → List (Plane.Point π) → Walk.Rel π → Walk.Rel π) where
  open Plane π
  open Walk π
  open Walk.Steps π p q makeRest pentRel topRel
  rest = makeRest p q
  seg = p ∷ q ∷ []
  poly = p ∷ q ∷ rest
  xs = unique (images poly (G.lines q (G.close rest p)))
  begin = just start
  src = pentRel p q rest (segmentRel p q)
  finalRel = topRel p q rest src
  inside : List Point → List Point → Bool
  inside = λ allowed zs → M.all (G.has allowed) zs
  s₂ = state (arc p q) seg (segmentRel p q)
  s₃ = polygonFrom p q rest (segmentRel p q)
  peak = just (reflectedState p q rest src)
  segment-step : same p p ≡ true → same p q ≡ false → bind up (bind up begin) ≡ just s₂
  segment-step a b rewrite a | b = refl
  module Tests (self : same p p ≡ true) (distinct : same p q ≡ false)
    (ms : marked p q seg ≡ true) (ss : inside seg seg ≡ true)
    (mp : marked p q poly ≡ true) (sp : inside seg poly ≡ false)
    (rp : read p q poly ≡ just rest) (pp : inside poly poly ≡ true) where
    step₃ : up s₂ ≡ just s₃
    step₃ = polygonChoice (read p q seg) (λ rr → inside (p ∷ q ∷ rr) seg) s₃ (λ rr → reflectedState p q rr (segmentRel p q)) ms ss
    step₄ : up s₃ ≡ peak
    step₄ = peakChoice (read p q poly) (λ rr → inside (p ∷ q ∷ rr) poly) (polygonFrom p q rest src) (λ rr → reflectedState p q rr src) rest mp sp rp pp
    actual : four up begin ≡ peak
    actual = chain (bind up (bind up begin)) s₂ s₃ peak (segment-step self distinct) step₃ step₄ where
      chain : ∀ m s t v → m ≡ just s → up s ≡ just t → up t ≡ v → bind up (bind up m) ≡ v
      chain .(just s) s t v refl e last = advance (up s) t v e last where
        advance : ∀ m t v → m ≡ just t → up t ≡ v → bind up m ≡ v
        advance .(just t) t v refl last = last
    table : Maybe State → List (List I.Evidence)
    table nothing = []
    table (just (state _ zs r)) = M.map (λ x → M.map (r x) zs) zs
    observed : table (four up begin) ≡ M.map (λ x → M.map (finalRel x) xs) xs
    observed = congTable (four up begin) peak actual where
      congTable : ∀ x y → x ≡ y → table x ≡ table y
      congTable x .x refl = refl


module Frame (π : Plane) (p q : Plane.Point π) (h : Bool) = Steps π p q (Walk.polygonRest π h) (Walk.polygonRelation π) (Walk.reflectedRelation π)
