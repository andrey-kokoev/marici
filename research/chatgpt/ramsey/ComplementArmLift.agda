{-# OPTIONS --cubical --safe #-}
module ComplementArmLift where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
open import PairSeedReplay using (Lift; old; arm; hub; embed)

flip : Bool → Bool
flip true = false
flip false = true

-- The constructor reads the old incidence, not a walk or an orientation.
-- eq is equality of old roles, r is the old coloring (false on the diagonal).
lift : ∀ {X} → (X → X → Bool) → (X → X → Bool) → Lift X → Lift X → Bool
lift eq r (old x) (old y) = r x y
lift eq r (old x) (arm y) = flip (r x y)
lift eq r (arm y) (old x) = flip (r x y)
lift eq r (arm x) (arm y) = P.and (flip (eq x y)) (flip (r x y))
lift eq r (arm _) hub = true
lift eq r hub (arm _) = true
lift _ _ _ _ = false

base = lift P.same (λ x y → P.same (P.other x) y)
ends : (P.End → Bool) → Bool
ends f = P.and (f P.left) (f P.right)
vertices : ∀ {X} → ((X → Bool) → Bool) → (Lift X → Bool) → Bool
vertices all f = P.and (f hub) (P.and (all (λ x → f (old x))) (all (λ x → f (arm x))))
-- Check every edge, including the diagonal, at the pair specialization.
seedSites : (P.Vertex → Bool) → Bool
seedSites f = P.and (f P.hub) (P.and (ends (λ x → f (P.old x))) (ends (λ x → f (P.arm x))))
baseAgrees : seedSites (λ x → seedSites (λ y → P.iff (base (embed x) (embed y)) (P.edge x y))) ≡ true
baseAgrees = refl

pentEq : P.Vertex → P.Vertex → Bool
pentEq x y = P.eq (P.position x) (P.position y)
result = lift pentEq P.edge
retained : ∀ x y → result (old x) (old y) ≡ P.edge x y
retained x y = refl

-- Verify the formula, without solving for any links. Ordered tuples range
-- over constructor roles directly; repeated sites are not tetrahedra.
Site = Lift P.Vertex
eq : Site → Site → Bool
eq (old x) (old y) = pentEq x y
eq (arm x) (arm y) = pentEq x y
eq hub hub = true
eq _ _ = false
safeAt : Site → Site → Site → Site → Bool
safeAt x y z w = P.or repeated (flip mono) where
  repeated = P.or (eq x y) (P.or (eq x z) (P.or (eq x w) (P.or (eq y z) (P.or (eq y w) (eq z w)))))
  same = P.iff (result x y)
  mono = P.and (same (result x z)) (P.and (same (result x w)) (P.and (same (result y z)) (P.and (same (result y w)) (same (result z w)))))
allSites = vertices seedSites
legal : allSites (λ x → allSites (λ y → allSites (λ z → allSites (safeAt x y z)))) ≡ true
legal = refl
