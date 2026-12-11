{-# OPTIONS --cubical --safe #-}
module LiftForkSaturation where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
import OppositePolePersistence as O

-- A pentagon cannot be partitioned into a red-independent red class
-- and a blue-independent blue class. Check also its color complement.
noSplit : (P.Vertex → P.Vertex → Bool) → Bool
noSplit edge = O.rows λ row → L.flip (P.and (O.pairClear true row edge) (O.pairClear false row edge))

-- Necessary tests for a site whose links to hub and pole are h and p.
-- If h is blue and p red, both tests apply on the old layer; if h is
-- red and p blue, both apply on the arm layer. Neither uses hub--pole.
blocked : Bool → Bool → Bool
blocked false true = noSplit O.oldEdge
blocked true false = noSplit O.armEdge
blocked false false = O.impossible false
blocked true true = O.impossible true

saturated : ∀ h p → blocked h p ≡ true
saturated false true = refl
saturated true false = refl
saturated false false = O.blueImpossible
saturated true true = O.redImpossible
