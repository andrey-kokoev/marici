{-# OPTIONS --safe --cubical --guardedness #-}
module PGAMarkedFrameTransfer where

open import Cubical.Foundations.Prelude
import Cubical.Data.Int as Z
import Cubical.Data.Nat as N
open import Agda.Builtin.Bool
import PGAMarkedReflection as M
import PGAFrameScalePositive as F
import PGALocalSimilarity as L
import PGAMirrorTransfer as Mirror
import PGASameTransfer as Same
import PGASameLengthTransfer as Length
import PGASegmentTestTransfer as Segment
import PGARepresentativeMetric as R
import PGAWeightedMetricTransfer as W
import PGAFrameAscentCheck as Ref
import PGAFrameLocalFromGeometry as Geometry
import PGAFrameReturnLaw as Return
import PGAAbstractJourney as A
import PGAPartnerClosure as PC
open import PGAIntegerFrameJoin using (point)
open import PGAReduceRepresentative using (nz1)

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (distinct : M.same u v ≡ false) (h : Bool) where
  module Local = L.Transfer u v fu fv distinct h
  module Lines = Mirror.Transfer u v fu fv distinct h
  module Compare = Same.Transfer u v fu fv distinct h
  module Seg = Segment.Transfer u v fu fv distinct h
  module Len = Length.Transfer u v fu fv distinct h
  module Metric = R.Transfer u v fu fv distinct h
  module G = Geometry.Target Ref.chart Local.Pt Lines.Ln
  ops : G.T.Ops
  ops = record
    { compare = λ {p P q Q} → Compare.compare {p} {P} {q} {Q}
    ; join = λ {p P q Q} → Lines.join-law {p} {P} {q} {Q}
    ; mirror = λ {l m p P} → Lines.mirror {l} {m} {p} {P}
    ; midpoint = λ {p P q Q} → Local.midpoint {p} {q} {P} {Q} }

  module Sim = Seg.Sim
  scaled-mark : ∀ {p q} s → R.NZ s → point (Sim.apply h p) ≡ L.V.scale s (point q) → Local.Pt p q
  scaled-mark {p} {q} s nz e = L.points (L.rel (Z.pos 1) s nz1 nz (L.V.xyz (Z.·IdL _) (Z.·IdL _) (Z.·IdL _) ∙ e))
  weight-nz : ∀ p → F.Finite p → R.NZ (Sim.two Z.· L.V.V.z (point p))
  weight-nz p fin = W.nonzero-product Sim.two (L.V.V.z (point p)) (λ e → N.snotz (Z.injPos e)) (W.nz-weight p fin)
  first : Local.Pt M.p u
  first = scaled-mark {M.p} {u} _ (weight-nz v fv) (Sim.origin h)
  second : Local.Pt M.q v
  second = scaled-mark {M.q} {v} _ (weight-nz u fu) (Sim.tip h)

  module T = G.Geometry.Tests ops u v h first second
  module Y = Return.Theorem Ref.chart u v h
  near-hand : ∀ s → L.hand s true ≡ s
  near-hand true = refl
  near-hand false = refl
  far-hand : ∀ s → L.hand s false ≡ PC.not s
  far-hand true = refl
  far-hand false = refl
  near : Local.Pt Ref.Test.near Y.near
  near = subst (λ s → Local.Pt Ref.Test.near (A.Plane.turn Ref.chart s u v)) (near-hand h) (Local.near {M.p} {M.q} first second)
  far : Local.Pt Ref.Test.far Y.far
  far = subst (λ s → Local.Pt Ref.Test.far (A.Plane.turn Ref.chart s v u)) (far-hand h) (Local.far {M.p} {M.q} first second)
  module Frame = T.Frame near far Seg.perp Seg.parallel Len.congruent Metric.dist
  module Endpoint = Frame.Endpoint Metric.inside
  open Endpoint public using (actual-tables; return1; double; restores)
