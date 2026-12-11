{-# OPTIONS --safe --cubical #-}
module PGAExposedJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
import PGAAbstractFrameCheck as T
import PGAExposedSideGrowth as E
import PGAAbstractJourney as A
import PGAMarkedReflection as M
import PGARootProjection as R
import PGAClosedJourney as D
import PGAClosureCertificate as Cert
import ReflectedPGACarrier as C
open T.W
open State

-- Rotate the input list only to enumerate mirror rows. This permutation
-- does not add or remove a site. Test all unordered pairs for exposure.
rotate : List M.Point → List M.Point
rotate [] = []
rotate (x ∷ xs) = xs M.++ (x ∷ [])
module Step (hand : Bool) (p q : M.Point) where
  module S = E.G.Rule E.left hand
  observe : List M.Point → List M.Point → Rel → Maybe State
  observe xs ys r with read p q xs
  ... | just rest = just (state (arc p q) ys (fill 4 p ys Source.relation)) where
    module Source = R.Root M.same M.join M.mirror (A.Plane.congruent T.chart) (A.Plane.parallel T.chart) (A.Plane.strip T.chart) p q rest r
  ... | nothing with read p q ys
  ...   | nothing = nothing
  ...   | just rest = just (state (arc p q) ordered (fill 3 p ordered (cycle p q rest (r p q)))) where
    -- Normalize storage of boundary sites already in ys; retain all sites.
    ordered = unique (ys M.++ (p ∷ q ∷ rest))

  advance : List M.Point → Rel → Maybe State
  advance xs r with C.and (marked p q xs) (S.exposed xs p q)
  ... | false = nothing
  ... | true = observe xs (S.carrier p q xs (rotate xs)) r

module Journey (origin tip : M.Point) (hand : Bool) where
  module Base = T.W.Frame origin tip hand
  up : State → Maybe State
  up (state bare xs r) = Base.up (state bare xs r)
  up (state (arc p q) xs r) = Step.advance hand p q xs r
  ascend = Base.four up
  tour : Maybe State → Maybe State
  tour s = Base.four Base.down (ascend s)

open Journey M.p M.q true public
peak : ascend T.begin ≡ T.top
peak = refl
one-return : tour T.begin ≡ T.begin
one-return = refl
two-return : tour (tour T.begin) ≡ T.begin
two-return = refl
one-regrowth : ascend (tour T.begin) ≡ T.top
one-regrowth = refl
two-regrowth : ascend (tour (tour T.begin)) ≡ T.top
two-regrowth = refl
stop : T.F.bind up (ascend T.begin) ≡ nothing
stop = refl
mark-restored : mark (T.unbox (ascend (tour (tour T.begin)))) ≡ arc M.p M.q
mark-restored = refl
pairs-restored : Cert.auditTable (T.look (ascend (tour (tour T.begin)))) ≡ D.report 136 0 true true
pairs-restored = T.full
