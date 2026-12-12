{-# OPTIONS --safe --cubical #-}
module PGAOffDiagonalFinish where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
import PGAOffDiagonalDeduction as New
import PGAObserved34Step as Old
import PGAObservedGrid as Grid
import PGAFrameAscentCheck as Ref
import PGAInheritedRelation as I
import PGARootProjection as R
open import PGAAbstractJourney using (Plane; module Walk)
open import ReflectedPGACarrier using (and)

module Edge (π : Plane) where
  module W = Walk π
  open Plane π
  open W.State
  module Build (p q r s a : Point) (eight : List Point) (e : W.Rel) where
    rest = r ∷ s ∷ a ∷ []
    poly = p ∷ q ∷ rest
    hinges = W.G.lines q (W.G.close rest p)
    sites₁₇ = W.unique (W.images poly hinges)
    module Raw = R.Root same join mirror congruent parallel strip p q rest (W.restrict poly e)
    -- Carry the eight-site observations forward, including any conflict
    -- with independently reflected evidence. Fill only missing entries.
    partial : W.Rel
    partial x y = I.merge (W.restrict eight e x y) (Raw.relation x y)
    peak = W.state (W.arc p q) sites₁₇ (W.fill 4 p sites₁₇ partial)
  grow : W.State → Maybe W.State
  grow (W.state (W.arc p q) xs@(i ∷ j ∷ r ∷ s ∷ a ∷ b ∷ c ∷ d ∷ []) e) with and (same p i) (same q j)
  ... | true = just (Build.peak p q r s a xs e)
  ... | false = nothing
  grow _ = nothing

  -- Recover the pentagon from the current peak. Regenerate the proposed
  -- eight-site parent, then check every site and ordered pair at the peak.
  cut : W.State → Maybe W.State
  cut (W.state W.bare _ _) = nothing
  cut (W.state (W.arc p q) xs e) with W.read p q xs
  ... | just (r ∷ s ∷ a ∷ []) = verify candidate where
    rs = r ∷ s ∷ a ∷ []
    candidate = New.Edge.Build.lifted π p q r s a (W.polygonRelation p q rs (W.segmentRel p q))
    open import PGAMarkedReflection using (all)
    verify : W.State → Maybe W.State
    verify t with and (all (W.G.has xs) (sites t)) (all (λ x → all (λ y → I.sameE (obs t x y) (e x y)) (sites t)) (sites t))
    ... | true = just t
    ... | false = nothing
  ... | _ = nothing

module E = Edge Ref.chart
module W = Old.W
module T = Grid.Test Ref.chart
middle = Old.unbox New.lifted
result = Old.unbox (E.grow middle)

-- Check the actual result, not the old reference ascent.
peak-ok : T.check Grid.four Grid.four result ≡ true
peak-ok = refl
cut-ok : E.cut result ≡ just middle
cut-ok = refl

bind = Ref.F.bind
tour : Maybe W.State → Maybe W.State
tour s = bind New.E.cut (bind E.cut (bind E.grow (bind New.E.grow s)))
double-suffix : tour (tour (just Old.source)) ≡ just Old.source
double-suffix = refl
