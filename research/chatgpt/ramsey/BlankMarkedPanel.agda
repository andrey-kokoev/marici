{-# OPTIONS --cubical --safe #-}
module BlankMarkedPanel where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import PentagonForwardMark using (north; east; south; west)
import ConeHistoryEight as H
open H using (Vertex; c; s)
import CompletedPivotFrame as F
import SewnCornerSpoke as S
import PairForwardSeed as P
open import PathHubBankObstruction using (all; same)

-- A permutation of contact columns, not a change to the marked input.
shift : Vertex → Vertex
shift (c north) = c south
shift (c east) = c west
shift (c south) = s west
shift (c west) = s south
shift (s north) = c east
shift (s east) = c north
shift (s south) = s east
shift (s west) = s north
move : Nat → Vertex → Vertex
move zero y = y
move (suc n) y = shift (move n y)
phase : (Nat → Bool) → Bool
phase f = P.and (P.and (P.and (f 0) (f 1)) (P.and (f 2) (f 3))) (P.and (P.and (f 4) (f 5)) (P.and (f 6) (f 7)))
exists : (Nat → Bool) → Bool
exists f = S.not (phase (λ t → S.not (f t)))

panel : Nat → Vertex → Vertex → Bool
panel t x y = S.red (F.R x) (F.B (move t y))
-- Here first/second are the pivot banks, not the transverse copies.
edge : Nat → S.Site → S.Site → Bool
edge _ S.pole (S.first _) = true
edge _ (S.first _) S.pole = true
edge _ (S.first x) (S.first y) = F.completed x y
edge _ (S.second x) (S.second y) = P.and (S.not (same x y)) (S.not (F.completed x y))
edge t (S.first x) (S.second y) = panel t x y
edge t (S.second y) (S.first x) = panel t x y
edge _ _ _ = false
clear : Nat → Bool
clear t = S.not (S._∨_ (K.tetra true S.sites) (K.tetra false S.sites)) where
  module K = S.Check (edge t)
allLegal : phase clear ≡ true
allLegal = refl

-- For every named contact exhibit both possibilities inside this family.
undecided : all (λ x → all (λ y → P.and (exists (λ t → panel t x y))
                                      (exists (λ t → S.not (panel t x y))))) ≡ true
undecided = refl
