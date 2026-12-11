{-# OPTIONS --cubical --safe #-}
module CompletedPivotFrame where

import ConeHistoryEight as H
import SewnCornerSpoke as S
import PairForwardSeed as P
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PentagonForwardMark using (Direction; north; east; south; west)
open import PathHubBankObstruction using (all; same)

-- Raw roles in either pole bank: c means the first copy, s the second.
-- This permutation names the historical square and its four spokes in it.
open H using (Vertex; c; s)
chart : Vertex → Vertex
chart (c north) = c north
chart (c east) = c south
chart (c south) = s north
chart (c west) = s south
chart (s north) = s east
chart (s east) = s west
chart (s south) = c west
chart (s west) = c east
back : Vertex → Vertex
back (c north) = c north
back (c south) = c east
back (s north) = c south
back (s south) = c west
back (s east) = s north
back (s west) = s east
back (c west) = s south
back (c east) = s west
bijection : all (λ x → P.and (same (back (chart x)) x) (same (chart (back x)) x)) ≡ true
bijection = refl

mate : Direction → Direction
mate north = east
mate east = north
mate south = west
mate west = south
extra : Vertex → Vertex → Bool
extra (s i) (s j) = H.eq (mate i) j
extra _ _ = false
completed : Vertex → Vertex → Bool
completed x y = P.or (H.red x y) (extra x y)
R B : Vertex → S.Site
R x = S.redBank (chart x)
B x = S.blueBank (chart x)
-- Blue adjacency, like red, is loopless.
blue : Vertex → Vertex → Bool
blue x y = P.and (S.not (same x y)) (S.not (S.red (B x) (B y)))
recover : all (λ x → all (λ y → P.and (P.iff (completed x y) (S.red (R x) (R y))) (P.iff (completed x y) (blue x y)))) ≡ true
recover = refl

-- Rotation transports the added matching to the other adjacent matching;
-- the unmarked historical frame alone does not select this phase.
neutralFails : extra (s north) (s east) ≡ true
neutralFails = refl
rotatedAbsent : extra (s (H.next north)) (s (H.next east)) ≡ false
rotatedAbsent = refl
