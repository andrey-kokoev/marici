{-# OPTIONS --safe --cubical #-}
module PGAMovedFrameTransferCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAAbstractJourney
import PGAFrameAscentCheck as A
import PGAFrameReturnLaw as L
import PGAFrameAscentLaw as U
import PGAReflectedMetricCheck as B
import PGABoundaryReadback as G
import PGAMarkedReflection as M
import PGARootProjection as R
import PGAInheritedRelation as I
import PGAClosedJourney as D

module Moved = L.Theorem A.chart G.p′ G.q′ false
laws : Moved.Local
laws = record { self = refl ; distinct = refl ; ms = refl ; ss = refl ; mp = refl ; sp = refl ; rp = refl ; pp = refl ; mx = refl ; sx = refl ; rx = refl ; px = refl }
module J = U.Theorem.Journey A.chart G.p′ G.q′ false laws
open import Agda.Builtin.Maybe
module F = Walk.Frame A.chart G.p′ G.q′ false
pent = F.bind F.up (F.bind F.up (F.bind F.up A.begin))
module Original = R.Chart M.p M.q A.Test.rest (B.source B.pent)
module Image = R.Chart G.p′ G.q′ Moved.rest (B.source pent)
ordered : D.zipEq M.same Moved.xs (M.map G.place A.Test.xs) ≡ true
ordered = refl
raw-table : D.encode Moved.xs Image.relation ≡ D.encode A.Test.xs Original.relation
raw-table = refl
