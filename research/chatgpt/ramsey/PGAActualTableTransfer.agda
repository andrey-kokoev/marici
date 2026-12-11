{-# OPTIONS --safe --cubical #-}
module PGAActualTableTransfer where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAAbstractJourney
open import PGAProjectiveSiteTransfer using (Rows; cons; nil)
import PGAProjectiveFillTransfer as Transfer
import PGAProjectiveRawTransfer as Raw
import PGAActualReturnLaw as Actual
import PGAMarkedReflection as M
import PGAInheritedRelation as I

matrix : ∀ {X : Set} → List X → (X → X → I.Evidence) → List (List I.Evidence)
matrix xs r = M.map (λ x → M.map (r x) xs) xs

module Builders (π : Plane) where
  open Plane π
  open Walk π
  On = Point → Point → List Point → List Point → Rel → Rel
  sites : Point → Point → List Point → List Point
  sites p q rs = unique (images (p ∷ q ∷ rs) (G.lines q (G.close rs p)))
  module Use (pent top : On) where
    polygon : Point → Point → List Point → Rel → Rel
    polygon p q rs = pent p q rs (p ∷ q ∷ rs)
    reflected : Point → Point → List Point → Rel → Rel
    reflected p q rs = top p q rs (sites p q rs)
    calculated : Point → Point → List Point → List Point → List Point → List (List I.Evidence)
    calculated p q rs ps xs = matrix xs (top p q rs xs (pent p q rs ps (segmentRel p q)))

module Law (π ρ : Plane) (Pt : Plane.Point π → Plane.Point ρ → Set) (Ln : Plane.Line π → Plane.Line ρ → Set) where
  module P = Plane π
  module Q = Plane ρ
  module T = Transfer.Law π ρ Pt Ln
  module Pair = Raw.Proof.Pair π ρ Pt Ln
  module Bridge (pa ta : Builders.On π) (pb tb : Builders.On ρ) where
    module A = Builders.Use π pa ta
    module B = Builders.Use ρ pb tb
    module Runs (p q : P.Point) (u v : Q.Point) (h k : Bool)
      (rs : P.Point → P.Point → List P.Point) (ts : Q.Point → Q.Point → List Q.Point)
      (consistent : A.calculated p q (rs p q) (p ∷ q ∷ rs p q) (Builders.sites π p q (rs p q)) ≡ B.calculated u v (ts u v) (u ∷ v ∷ ts u v) (Builders.sites ρ u v (ts u v))) where
      module U = Actual.Generic π p q h rs A.polygon A.reflected
      module V = Actual.Generic ρ u v k ts B.polygon B.reflected
      module Proof (left : U.L.Local) (right : V.L.Local) where
        module J = U.Journey left
        module K = V.Journey right
        module F = Walk.Steps π p q rs A.polygon A.reflected
        module G = Walk.Steps ρ u v ts B.polygon B.reflected
        outputA = J.table (F.four F.up U.Path.begin)
        outputB = K.table (G.four G.up V.Path.begin)
        via : ∀ {X : Set} (a b c d : X) → a ≡ b → b ≡ c → d ≡ c → a ≡ d
        via a .a .a .a refl refl refl = refl
        actual-tables : outputA ≡ outputB
        actual-tables = via outputA (A.calculated p q (rs p q) U.Path.poly U.Path.xs) (B.calculated u v (ts u v) V.Path.poly V.Path.xs) outputB J.observed consistent K.observed

  module PGA = Bridge (Walk.polygonOn π) (Walk.reflectedOn π) (Walk.polygonOn ρ) (Walk.reflectedOn ρ)
  module Frame (p q : P.Point) (u v : Q.Point) (h k : Bool) (o : T.L.Ops) (a : Pt p u) (b : Pt q v)
    (metric : Pair.Four P.congruent Q.congruent) (par : Pair.Four P.parallel Q.parallel)
    (strip : ∀ {x X y Y z Z} → Pt x X → Pt y Y → Pt z Z → P.strip x y z ≡ Q.strip X Y Z) where
    module F = T.Proof o
    agree : ∀ {rs ts ps qs xs ys} → Rows Pt rs ts → Rows Pt ps qs → Rows Pt xs ys → PGA.A.calculated p q rs ps xs ≡ PGA.B.calculated u v ts qs ys
    agree tail poly sites = F.Frame.Growth.result p q u v a b tail poly sites metric par strip
    module Sites = F.S.Frame p q u v h k
    module Turns (n : Pt Sites.S.near Sites.T.near) (d : Pt Sites.S.far Sites.T.far) where
      open T.L.Ops o using (midpoint)
      tail : Rows Pt Sites.S.rest Sites.T.rest
      tail = cons (midpoint b d) (cons (midpoint d n) (cons n nil))
      module Runs = PGA.Runs p q u v h k (Walk.polygonRest π h) (Walk.polygonRest ρ k) (agree tail (cons a (cons b tail)) (Sites.peak a b n d))
