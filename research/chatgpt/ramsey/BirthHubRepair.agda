{-# OPTIONS --cubical --safe #-}
module BirthHubRepair where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
open import PairSeedReplay using (Lift; old; arm; hub; embed)

-- Read the previous birth role, not the order of the seed endpoints.
data Origin : Set where inherited spoke center : Origin
origin : P.Vertex → Origin
origin (P.old _) = inherited
origin (P.arm _) = spoke
origin P.hub = center
keepCross : Origin → Origin → Bool
keepCross center inherited = false
keepCross _ _ = true
repair : ∀ {X} → (X → Origin) → (X → X → Bool) → (X → X → Bool) → Lift X → Lift X → Bool
repair tag eq r (old x) (arm y) = P.and (keepCross (tag x) (tag y)) (L.flip (r x y))
repair tag eq r (arm y) (old x) = P.and (keepCross (tag x) (tag y)) (L.flip (r x y))
repair tag eq r x y = L.lift eq r x y
base = repair (λ (_ : P.End) → inherited) P.same (λ x y → P.same (P.other x) y)
seedAgrees : L.seedSites (λ x → L.seedSites (λ y → P.iff (base (embed x) (embed y)) (P.edge x y))) ≡ true
seedAgrees = refl
fixed = repair origin L.pentEq P.edge
retained : ∀ x y → fixed (old x) (old y) ≡ P.edge x y
retained x y = refl

data Guest : Set where a b c d : Guest
-- A witness, not an orientation-independent guest-selection algorithm.
row : Guest → L.Site → Bool
row a (old (P.old P.right)) = true
row a (old (P.arm P.right)) = true
row a (old P.hub) = true
row a (arm (P.old P.left)) = true
row a (arm P.hub) = true
row b (old (P.old P.left)) = true
row b (old P.hub) = true
row b (old (P.arm P.left)) = true
row b (arm (P.old P.right)) = true
row b (arm P.hub) = true
row c (old (P.old P.left)) = true
row c (old (P.arm P.right)) = true
row c (old P.hub) = true
row c (arm (P.old _)) = true
row c hub = true
row d (old (P.old _)) = true
row d (old P.hub) = true
row d (old (P.arm P.left)) = true
row d (arm (P.arm P.left)) = true
row d hub = true
row _ _ = false
link : Guest → Guest → Bool
link a d = true
link d a = true
link b c = true
link c b = true
link c d = true
link d c = true
link _ _ = false
same : Guest → Guest → Bool
same a a = true
same b b = true
same c c = true
same d d = true
same _ _ = false

data Site : Set where keep : L.Site → Site ; add : Guest → Site
edge eq : Site → Site → Bool
edge (keep x) (keep y) = fixed x y
edge (keep x) (add y) = row y x
edge (add x) (keep y) = row x y
edge (add x) (add y) = link x y
eq (keep x) (keep y) = L.eq x y
eq (add x) (add y) = same x y
eq _ _ = false
sites : (Site → Bool) → Bool
sites f = P.and (L.allSites (λ x → f (keep x))) (P.and (f (add a)) (P.and (f (add b)) (P.and (f (add c)) (f (add d)))))
clear : Site → Site → Site → Site → Bool
clear x y z w = P.or repeated (L.flip mono) where
  repeated = P.or (eq x y) (P.or (eq x z) (P.or (eq x w) (P.or (eq y z) (P.or (eq y w) (eq z w)))))
  k = P.iff (edge x y)
  mono = P.and (k (edge x z)) (P.and (k (edge x w)) (P.and (k (edge y z)) (P.and (k (edge y w)) (k (edge z w)))))
legal : sites (λ x → sites (λ y → sites (λ z → sites (clear x y z)))) ≡ true
legal = refl
