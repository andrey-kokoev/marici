{-# OPTIONS --cubical --safe #-}
module PanelRowContinuation where

open import Agda.Builtin.Bool
import PairForwardSeed as P
import ConeHistoryEight as H
import CompletedPivotFrame as F
open import PathHubBankObstruction using (all; same)
open import Agda.Builtin.Equality
open import SewnCornerSpoke using (not)
open P using (and; or)
open H using (Vertex)
open F using (completed)
any : (Vertex → Bool) → Bool
any f = not (all (λ x → not (f x)))
-- A detour x-u-v-y around an edge x-y is the rest of a square.
detour : Vertex → Vertex → Vertex → Bool
detour x y u = and (not (same u y)) (and (completed x u) (any (λ v →
  and (not (same v x)) (and (completed u v) (completed v y)))))
fork : Vertex → Vertex → Bool
fork x y = and (completed x y) (any (λ u → and (detour x y u) (any (λ v →
  and (not (same u v)) (detour x y v)))) )
rim : Vertex → Vertex → Bool
rim x y = and (completed x y) (not (fork x y))
only : (Vertex → Bool) → Bool
only f = and (any f) (all (λ x → all (λ y → or (not (and (f x) (f y))) (same x y))))
-- Choose the direction of a rim edge b-c. Both ends of the row path
-- are determined: a by the fork at b, d by continuing past c.
endsForced : all (λ b → all (λ c → or (not (rim b c))
  (and (only (fork b)) (only (λ d → and (rim c d) (not (same b d))))))) ≡ true
endsForced = refl
