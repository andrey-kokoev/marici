{-# OPTIONS --cubical --safe #-}
module BirthPathRepair where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
open import BirthHubRepair using (Origin; inherited; spoke; center; origin)
open import PairSeedReplay using (Lift; old; arm; hub; embed)

-- Use direct (rather than complementary) incidence from the previous
-- center to a noncenter's arm, and from a previous spoke to its own arm.
direct : Origin → Origin → Bool → Bool
direct center inherited _ = true
direct center spoke _ = true
direct spoke spoke same = same
direct _ _ _ = false
cross : Bool → Bool → Bool
cross true r = r
cross false r = L.flip r
repair : ∀ {X} → (X → Origin) → (X → X → Bool) → (X → X → Bool) → Lift X → Lift X → Bool
repair tag eq r (old x) (arm y) = cross (direct (tag x) (tag y) (eq x y)) (r x y)
repair tag eq r (arm y) (old x) = cross (direct (tag x) (tag y) (eq x y)) (r x y)
repair tag eq r x y = L.lift eq r x y
base = repair (λ (_ : P.End) → inherited) P.same (λ x y → P.same (P.other x) y)
seedAgrees : L.seedSites (λ x → L.seedSites (λ y → P.iff (base (embed x) (embed y)) (P.edge x y))) ≡ true
seedAgrees = refl
fixed = repair origin L.pentEq P.edge
retained : ∀ x y → fixed (old x) (old y) ≡ P.edge x y
retained x y = refl

-- Reuse the seed pentagon as the guest carrier. Its red links are the
-- path obtained by opening the seed edge. No end is named in the rules.
link : P.Vertex → P.Vertex → Bool
link (P.old _) (P.old _) = false
link x y = P.edge x y
row : P.Vertex → L.Site → Bool
row (P.old i) (old (P.old j)) = P.same i j
row (P.old i) (old (P.arm j)) = P.same i j
row (P.old i) (old P.hub) = true
row (P.old i) (arm (P.old j)) = P.same (P.other i) j
row (P.old i) (arm (P.arm j)) = P.same i j
row (P.old i) (arm P.hub) = true
row (P.arm i) (old (P.old j)) = P.same i j
row (P.arm i) (old (P.arm j)) = P.same (P.other i) j
row (P.arm i) (arm (P.old j)) = P.same i j
row (P.arm i) (arm (P.arm j)) = P.same i j
row (P.arm _) hub = true
row P.hub (old _) = true
row P.hub hub = true
row _ _ = false

data Site : Set where keep : L.Site → Site ; add : P.Vertex → Site
edge eq : Site → Site → Bool
edge (keep x) (keep y) = fixed x y
edge (keep x) (add y) = row y x
edge (add x) (keep y) = row x y
edge (add x) (add y) = link x y
eq (keep x) (keep y) = L.eq x y
eq (add x) (add y) = L.pentEq x y
eq _ _ = false
sites : (Site → Bool) → Bool
sites f = P.and (L.allSites (λ x → f (keep x))) (L.seedSites (λ x → f (add x)))
clear : Site → Site → Site → Site → Bool
clear x y z w = P.or repeated (L.flip mono) where
  repeated = P.or (eq x y) (P.or (eq x z) (P.or (eq x w) (P.or (eq y z) (P.or (eq y w) (eq z w)))))
  k = P.iff (edge x y)
  mono = P.and (k (edge x z)) (P.and (k (edge x w)) (P.and (k (edge y z)) (P.and (k (edge y w)) (k (edge z w)))))
legal : sites (λ x → sites (λ y → sites (λ z → sites (clear x y z)))) ≡ true
legal = refl
