{-# OPTIONS --cubical --safe #-}
module MarkedRimPanel where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PentagonForwardMark using (north; east; south; west)
import ConeHistoryEight as H
open H using (Vertex; c; s)
import CompletedPivotFrame as F
import SewnCornerSpoke as S
import PairForwardSeed as P
open import PathHubBankObstruction using (all; same)
open import PanelRowContinuation using (rim; fork)

-- Orient the one-square cycle by the marked corner -> its own spoke.
-- The remaining steps are the nonbacktracking continuation of this edge.
step : Vertex → Vertex
step (c north) = s north
step (s north) = s south
step (s south) = c south
step (c south) = c east
step (c east) = s east
step (s east) = s west
step (s west) = c west
step (c west) = c north
rimRead : all (λ x → all (λ y → P.iff (rim x y) (P.or (same (step x) y) (same (step y) x)))) ≡ true
rimRead = refl

-- Synchronize equal birth roles in the two marked banks. No supplied
-- seam, copied panel, or searched row enters this definition.
row : Vertex → Vertex → Bool
row x y = P.or (fork x y) (P.or (same x y) (P.or (same (step x) y) (same (step (step x)) y)))
edge : S.Site → S.Site → Bool
edge S.pole (S.first _) = true
edge (S.first _) S.pole = true
edge (S.first x) (S.first y) = F.completed x y
edge (S.second x) (S.second y) = P.and (S.not (same x y)) (S.not (F.completed x y))
edge (S.first x) (S.second y) = row x y
edge (S.second y) (S.first x) = row x y
edge _ _ = false
module K = S.Check edge
redFree : K.tetra true S.sites ≡ false
redFree = refl
blueFree : K.tetra false S.sites ≡ false
blueFree = refl
