{-# OPTIONS --cubical --safe #-}
module SharedBoundaryFill where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import MarkedRimPanel as M
import CompletedPivotFrame as F
import SewnCornerSpoke as S
import ConeHistoryEight as H
import ConeBirthHistory as B
open import PathHubBankObstruction using (all; same)
open import PairSeedReplay using (Lift; old; arm; hub)
open P using (and; or; iff)

-- Bank-relative signs. The same positive incidence is red in the arm
-- bank and blue in the old bank. A stalled rim walk stays at its site.
module Fill {X : Set} (eq bank : X → X → Bool) (every : (X → Bool) → Bool) (step : X → X) where
  any : (X → Bool) → Bool
  any f = S.not (every (λ x → S.not (f x)))
  detour : X → X → X → Bool
  detour x y u = and (S.not (eq u y)) (and (bank x u) (any (λ v →
    and (S.not (eq v x)) (and (bank u v) (bank v y)))))
  fork : X → X → Bool
  fork x y = and (bank x y) (any (λ u → and (detour x y u) (any (λ v →
    and (S.not (eq u v)) (detour x y v)))) )
  contact : X → X → Bool
  contact x y = or (fork x y) (or (eq x y) (or (eq (step x) y) (eq (step (step x)) y)))
  edge : Lift X → Lift X → Bool
  edge (arm x) (arm y) = bank x y
  edge (old x) (old y) = and (S.not (eq x y)) (S.not (bank x y))
  edge (arm x) (old y) = contact x y
  edge (old y) (arm x) = contact x y
  edge hub (arm _) = true
  edge (arm _) hub = true
  edge _ _ = false

ends : (P.End → Bool) → Bool
ends f = and (f P.left) (f P.right)
-- The blue bank of the pair is read directly from its red seed edge.
pairBank : P.End → P.End → Bool
pairBank x y = and (S.not (P.same x y)) (S.not (P.same (P.other x) y))
module Pair = Fill P.same pairBank ends (λ x → x)
open import PairSeedReplay using (embed)
open import ComplementArmLift using (seedSites)
pentagon : seedSites (λ x → seedSites (λ y → iff (Pair.edge (embed x) (embed y)) (P.edge x y))) ≡ true
pentagon = refl

module Square = Fill same F.completed all M.step
asLift : S.Site → Lift H.Vertex
asLift S.pole = hub
asLift (S.first x) = arm x
asLift (S.second x) = old x
nextEdge : S.Site → S.Site → Bool
nextEdge x y = Square.edge (asLift x) (asLift y)
module K = S.Check nextEdge
clear : and (S.not (K.tetra true S.sites)) (S.not (K.tetra false S.sites)) ≡ true
clear = refl

-- The link between specializations is an induced pentagon, not just an
-- equality of output sizes. Use the history embedding in the arm bank.
keep : P.Pos → S.Site
keep i = S.first (H.embed (B.at i))
retained : P.all (λ i → P.all (λ j → iff (Pair.edge (embed (P.at i)) (embed (P.at j)))
                                      (nextEdge (keep i) (keep j)))) ≡ true
retained = refl
faithful : P.all (λ i → P.all (λ j → iff (same (H.embed (B.at i)) (H.embed (B.at j))) (P.eq i j))) ≡ true
faithful = refl
