{-# OPTIONS --cubical --safe #-}
module FirstMarkedBirth where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import FreeSingletonBirth as Z
import ConeBirthHistory as H
import OpenedBoundaryBank as O
import PairForwardSeed as P
import SewnCornerSpoke as S
open import PairSeedReplay using (Lift; old; arm; hub)

-- Birth, not an ordered pair assumed as input. The singleton stays old;
-- the new tip is fresh. A second birth leaves the [2,2]-free stage.
Pair = H.Add Z.After
root tip : Pair
root = H.old Z.born
tip = H.fresh
same : Pair → Pair → Bool
same (H.old _) (H.old _) = true
same H.fresh H.fresh = true
same _ _ = false
pairSites = root ∷ tip ∷ []

-- With two named colors nothing determines the first physical color.
-- Convention: the seed's color is the active relation, loops excluded.
physical : Bool → Pair → Pair → Bool
physical k x y with same x y
... | true = false
... | false = k
active : Bool → Pair → Pair → Bool
active k x y = P.and (S.not (same x y)) (P.iff k (physical k x y))
normalized : ∀ k → O.every pairSites (λ x → O.every pairSites (λ y → P.iff (active k x y) (S.not (same x y)))) ≡ true
normalized true = refl
normalized false = refl

-- Serialize each actual output without a chart. Only root and tip are
-- distinguished, by the two retained images of the seed birth roles.
liftSites : ∀ {X} → List X → List (Lift X)
liftSites xs = hub ∷ (O.map arm xs O.++ O.map old xs)
liftEq : ∀ {X} → (X → X → Bool) → Lift X → Lift X → Bool
liftEq eq (old x) (old y) = eq x y
liftEq eq (arm x) (arm y) = eq x y
liftEq eq hub hub = true
liftEq _ _ _ = false

module Run (k : Bool) where
  module A = O.Grow same (active k) pairSites root tip
  edgeA = A.Walk.Output.edge
  root′ tip′ : Lift A.V
  root′ = old (O.corner O.here) -- retained image of the old end
  tip′  = old (O.spoke O.here)  -- retained image of the fresh end
  module B = O.Grow (liftEq A.same) edgeA (liftSites A.sites) root′ tip′

  three : ∀ {X : Set} → (X → X → Bool) → (X → X → Bool) → X → X → X → Bool
  three eq edge x y z = P.or (P.or (eq x y) (P.or (eq x z) (eq y z)))
    (S.not (P.and (P.iff (edge x y) (edge x z)) (P.iff (edge x y) (edge y z))))
  clearA = O.every (liftSites A.sites) (λ x → O.every (liftSites A.sites) (λ y → O.every (liftSites A.sites) (three (liftEq A.same) edgeA x y)))

  -- Clique test on the generated carrier itself: filter the remaining
  -- sites by the sign to the selected site and test the smaller clique.
  V = Lift B.V
  sites = liftSites B.sites
  edge = B.Walk.Output.edge
  neighbors : Bool → V → List V → List V
  neighbors k x [] = []
  neighbors k x (y ∷ ys) with P.iff k (edge x y)
  ... | true = y ∷ neighbors k x ys
  ... | false = neighbors k x ys
  extend : Bool → (List V → Bool) → List V → Bool
  extend k p [] = false
  extend k p (x ∷ xs) = P.or (p (neighbors k x xs)) (extend k p xs)
  nonempty : List V → Bool
  nonempty [] = false
  nonempty (_ ∷ _) = true
  tetra : Bool → Bool
  tetra t = extend t (extend t (extend t nonempty)) sites
  clearB = S.not (P.or (tetra true) (tetra false))

complete : ∀ k → P.and (Run.clearA k) (Run.clearB k) ≡ true
complete true = refl
complete false = refl
