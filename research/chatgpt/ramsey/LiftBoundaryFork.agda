{-# OPTIONS --cubical --safe #-}
module LiftBoundaryFork where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import ComplementArmLift as L
import PairForwardSeed as P
open import PairSeedReplay using (old; arm; hub)

-- New pole faces the two inherited layers opposite to the previous hub.
row : Bool → L.Site → Bool
row c (old _) = true
row c (arm _) = false
row c hub = c

-- The only new tetrahedra to inspect consist of the new pole and an
-- inherited triangle. No ordering of either layer enters the rule.
clear : Bool → L.Site → L.Site → L.Site → Bool
clear c x y z = P.or repeated (L.flip mono) where
  repeated = P.or (L.eq x y) (P.or (L.eq x z) (L.eq y z))
  same = P.iff (row c x)
  mono = P.and (same (row c y)) (P.and (same (row c z)) (P.and (same (L.result x y)) (P.and (same (L.result x z)) (same (L.result y z)))))

legalExtension : ∀ c → L.allSites (λ x → L.allSites (λ y → L.allSites (clear c x y))) ≡ true
legalExtension true = refl
legalExtension false = refl

-- If both candidate poles are inserted, the edge between them has no
-- legal color: exhibit a matching pair of common neighbors for either.
a = P.old P.left
b = P.old P.right
u v : Bool → L.Site
u true = old a
u false = arm a
v true = old b
v false = arm b
blocked : ∀ link → P.and (L.flip (L.eq (u link) (v link)))
  (P.and (P.iff link (L.result (u link) (v link)))
  (P.and (P.iff link (row true (u link))) (P.and (P.iff link (row true (v link)))
  (P.and (P.iff link (row false (u link))) (P.iff link (row false (v link))))))) ≡ true
blocked true = refl
blocked false = refl
