{-# OPTIONS --safe --cubical #-}
module PGAFrameLocalFromGeometry where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAAbstractJourney
open import PGAProjectiveSiteTransfer using (Rows; nil; cons; module Transfer)
import PGAFrameReturnLaw as R
import PGAActualTableTransfer as Tables
import PGAFrameWinnerCheck as Cert
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGALocalTestTransfer as L

-- No target Local record and no target winner certificates as inputs.
module Target (ρ : Plane) (Pt : M.Point → Plane.Point ρ → Set) (Ln : M.Line → Plane.Line ρ → Set) where
  module P = Plane Ref.chart
  module Q = Plane ρ
  module T = Transfer.Law Ref.chart ρ Pt Ln
  module Geometry (o : T.Ops) where
    module H = L.Law.Proof Ref.chart ρ Pt Ln o
    module Tests (u v : Q.Point) (k : Bool) (a : Pt M.p u) (b : Pt M.q v) where
      module Y = R.Theorem ρ u v k
      module X = Ref.Test
      module Frame (near : Pt X.near Y.near) (far : Pt X.far Y.far)
        (per : H.Four P.perp Q.perp) (par : H.Four P.parallel Q.parallel) (metric : H.Four P.congruent Q.congruent)
        (dist : ∀ {i j k x y z} → Pt i x → Pt j y → Pt k z → P.closer i j k ≡ Q.closer x y z) where
        open T.Ops o
        r = midpoint b far
        s = midpoint far near
        module Read = H.Reads per par metric dist a b r s near
        tail : Rows Pt X.rest Y.rest
        tail = cons r (cons s (cons near nil))
        seg : Rows Pt X.seg Y.seg
        seg = cons a (cons b nil)
        poly : Rows Pt X.poly Y.poly
        poly = cons a (cons b tail)
        lines = H.S.lines b (H.S.close tail a)
        sites : Rows Pt X.xs Y.xs
        sites = H.S.unique (H.S.images poly lines)
        -- The source seed is duplicate-free. The same ordered occurrences
        -- survive at the end of the target image list, without normalizing
        -- or comparing target coordinate triples for propositional equality.
        fresh : H.Fresh X.poly
        fresh = H.cons refl (H.cons refl (H.cons refl (H.cons refl (H.cons refl H.nil))))
        ar : H.Anchor M.r (Q.midpoint v Y.far) X.poly Y.poly
        ar = H.next (H.next (H.here refl refl))
        as′ : H.Anchor M.s (Q.midpoint Y.far Y.near) X.poly Y.poly
        as′ = H.next (H.next (H.next (H.here refl refl)))
        an : H.Anchor M.a Y.near X.poly Y.poly
        an = H.next (H.next (H.next (H.next (H.here refl refl))))
        keep : ∀ {w W} → H.Anchor w W X.poly Y.poly → H.Anchor w W X.xs Y.xs
        keep i = H.images poly lines (H.retained poly fresh i)
        rp = Read.recover poly ar as′ an (Cert.get Cert.P.a refl) (Cert.get Cert.P.r refl) (Cert.get Cert.P.s refl)
        rx = Read.recover sites (keep ar) (keep as′) (keep an) (Cert.get Cert.X.a refl) (Cert.get Cert.X.r refl) (Cert.get Cert.X.s refl)
        module V = X.Local Ref.laws
        self′ = L.carry (compare a a) V.self
        distinct′ = L.carry (compare a b) V.distinct
        ms′ = L.carry (H.marks a b seg) V.ms
        ss′ = L.carry (H.inside seg seg) V.ss
        mp′ = L.carry (H.marks a b poly) V.mp
        sp′ = L.carry (H.inside seg poly) V.sp
        pp′ = L.carry (H.inside poly poly) V.pp
        mx′ = L.carry (H.marks a b sites) V.mx
        sx′ = L.carry (H.inside seg sites) V.sx
        px′ = L.carry (H.inside poly sites) V.px
        laws : Y.Local
        laws = record
          { self = self′ ; distinct = distinct′ ; ms = ms′ ; ss = ss′ ; mp = mp′ ; sp = sp′ ; pp = pp′
          ; mx = mx′ ; sx = sx′ ; px = px′
          ; rp = rp ; rx = rx }
        module Endpoint (strip : ∀ {i j k x y z} → Pt i x → Pt j y → Pt k z → P.strip i j k ≡ Q.strip x y z) where
          module Transfer′ = Tables.Law.Frame Ref.chart ρ Pt Ln M.p M.q u v true k o a b metric par strip
          module Runs = Transfer′.Turns.Runs near far
          module Result = Runs.Proof Ref.laws laws
          open Result public using (actual-tables)
          open Result.K public using (return1; double; restores)
