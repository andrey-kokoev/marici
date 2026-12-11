{-# OPTIONS --cubical --safe #-}
module LiftLockedLinks where

import ComplementArmLift as L
import PairForwardSeed as P
open import PairSeedReplay using (old; arm; hub)
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open L using (Site; eq; result; flip; allSites)
open P using (and; or; iff)

-- To obstruct the flip of xy it is necessary and sufficient to find a
-- target-colored edge inside its common target-colored neighborhood:
-- the other five edges of the new tetrahedron are untouched.
anySite : (Site → Bool) → Bool
anySite f = flip (allSites (λ x → flip (f x)))

locked : Site → Site → Bool
locked x y = anySite (λ a → and (common a) (anySite (λ b →
  and (common b) (and (flip (eq a b)) (hit a b))))) where
  hit : Site → Site → Bool
  hit = λ a b → iff (result a b) (flip (result x y))
  common : Site → Bool
  common = λ a → and (flip (or (eq x a) (eq y a))) (and (hit x a) (hit y a))

-- Domain: distinct endpoints, at least one outside the inherited pentagon.
-- Apart from the hub, precisely old-neighbor labels give locked links.
classification : Site → Site → Bool
classification (old _) (old _) = true
classification hub hub = true
classification hub y = locked hub y
classification x hub = locked x hub
classification (old x) (arm y) = iff (locked (old x) (arm y)) (P.edge x y)
classification (arm x) (old y) = iff (locked (arm x) (old y)) (P.edge x y)
classification (arm x) (arm y) = or (L.pentEq x y) (iff (locked (arm x) (arm y)) (P.edge x y))

allLockedExactly : allSites (λ x → allSites (classification x)) ≡ true
allLockedExactly = refl
