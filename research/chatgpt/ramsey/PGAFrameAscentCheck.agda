{-# OPTIONS --safe --cubical #-}
module PGAFrameAscentCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PGAAbstractJourney
open import Agda.Builtin.Maybe
import PGAInheritedRelation as I
import PGABoundaryReadback as B
import PGASupportJourney as S
import PGARootProjection as R
import PGAMarkedReflection as M
import PGAFrameReturnLaw as L
import PGAFrameAscentLaw as A

-- Same chart operations as PGAAbstractFrameCheck; no closure certificate is needed.
chart : Plane
chart = record { Point = M.Point ; Line = M.Line ; same = M.same ; join = M.join
  ; mirror = M.mirror ; congruent = I.sameLength ; parallel = B.parallel ; perp = B.perp
  ; closer = B.closer ; strip = R.strip ; turn = λ h p q → S.local h p q 0 2
  ; midpoint = λ p q → S.local true p q 1 0 }
module Test = L.Theorem chart M.p M.q true
laws : Test.Local
laws = record { self = refl ; distinct = refl ; ms = refl ; ss = refl
              ; mp = refl ; sp = refl ; rp = refl ; pp = refl
              ; mx = refl ; sx = refl ; rx = refl ; px = refl }
module J = A.Theorem.Journey chart M.p M.q true laws
module F = Walk.Frame chart M.p M.q true
begin = just (Walk.start chart)
double : F.tour (F.tour begin) ≡ begin
double = J.double
restores : F.four F.up (F.tour (F.tour begin)) ≡ F.four F.up begin
restores = J.restores
