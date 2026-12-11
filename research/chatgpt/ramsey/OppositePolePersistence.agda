{-# OPTIONS --cubical --safe #-}
module OppositePolePersistence where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
import LiftBoundaryFork as F
open import PairSeedReplay using (old; arm; hub)

-- Quantify over color assignments by constructor, without indexing or sizes.
both : (Bool → Bool) → Bool
both f = P.and (f true) (f false)
rows : ((P.Vertex → Bool) → Bool) → Bool
rows test = both λ a → both λ b → both λ c → both λ d → both λ e → test (tab a b c d e) where
  tab : Bool → Bool → Bool → Bool → Bool → P.Vertex → Bool
  tab a b c d e (P.old P.left) = a
  tab a b c d e (P.old P.right) = b
  tab a b c d e (P.arm P.left) = c
  tab a b c d e (P.arm P.right) = d
  tab a b c d e P.hub = e

-- Neighbor set in the tested color must contain no triangle. First
-- prune pairs in either layer: the pole sees all old red / all arms blue,
-- and the hub sees exactly the opposite. A same-colored attachment to
-- both poles therefore forbids a matching pair in either layer.
pairClear : Bool → (P.Vertex → Bool) → (P.Vertex → P.Vertex → Bool) → Bool
pairClear k s edge = L.seedSites λ x → L.seedSites λ y → L.flip
  (P.and (L.flip (L.pentEq x y)) (P.and (P.iff k (s x)) (P.and (P.iff k (s y)) (P.iff k (edge x y)))))

-- A mixed-layer triangle with both same-layer endpoints in s and the
-- remaining endpoint in t can already block the new site, without a pole.
mixedClear : (P.Vertex → Bool) → (P.Vertex → Bool) → (P.Vertex → P.Vertex → Bool) → Bool
mixedClear s t edge = L.seedSites λ x → L.seedSites λ y → L.seedSites λ z → L.flip
  (P.and (L.flip (L.pentEq x y)) (P.and (same x (s y)) (P.and (same x (t z)) (P.and (same x (edge x y)) (P.and (same x (cross x z)) (same x (cross y z))))))) where
  same : P.Vertex → Bool → Bool
  same = λ x → P.iff (s x)
  cross : P.Vertex → P.Vertex → Bool
  cross = λ x z → L.flip (P.edge x z)

oldEdge armEdge : P.Vertex → P.Vertex → Bool
oldEdge = λ x y → L.result (old x) (old y)
armEdge = λ x y → L.result (arm x) (arm y)
-- Both directions of the cross formula agree on this source.
crossAgrees : L.seedSites (λ x → L.seedSites (λ z → P.iff (L.result (arm x) (old z)) (L.flip (P.edge x z)))) ≡ true
crossAgrees = refl
impossible : Bool → Bool
impossible k = rows λ s → P.or (L.flip (pairClear k s oldEdge))
  (rows λ t → L.flip (P.and (pairClear k t armEdge) (P.and (mixedClear s t oldEdge) (mixedClear t s armEdge))))
redImpossible : impossible true ≡ true
redImpossible = refl
blueImpossible : impossible false ≡ true
blueImpossible = refl
