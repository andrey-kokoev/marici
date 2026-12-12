{-# OPTIONS --safe --cubical #-}
module PGAExposedStripGap where

-- Diagnosis of the existing site and observation rules, NOT a move.
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane)
import PGALocalStripCheck as B
import PGAExposedStripProbe as P
import PGAFrameAscentCheck as Ref
import PGAInheritedRelation as I
import PGARootProjection as R
import ReflectedPGACarrier as C

module W = B.L.W
open Plane Ref.chart

-- Select the first frame point by its definition in carrier, not a
-- coordinate or an audit failure. Use the same axes as Rule.grow.
gap : Maybe W.State → Bool
gap (just (W.state (W.arc p q) xs@(x ∷ y ∷ rest) e)) with P.Rule.grow p q xs
... | nothing = false
... | just ys = result where
  hs = P.Rule.axes p q xs
  module S = R.RootHinges same join mirror congruent parallel strip p q rest e hs
  m = midpoint q (turn false q p)
  result = C.and (W.G.has ys q) (C.and (W.G.has ys m)
           (C.and (S.K.G.has S.K.T.poly q)
           (C.and (not-live (S.K.T.live m)) (I.sameE (S.relation q m) I.missing)))) where
    not-live : Bool → Bool
    not-live true = false
    not-live false = true
gap _ = false

v-gap : gap P.v ≡ true
v-gap = refl
h-gap : gap P.h ≡ true
h-gap = refl
