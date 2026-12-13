{-# OPTIONS --cubical --safe #-}
module PartnerSets where
open import ContactDuality using (Both; both; Pick; pick)

-- A front need only contain a feasible upper representative of each solution.
module Frontier (X : Set) (_≤_ : X → X → Set)
                (transitive : ∀ x y z → x ≤ y → y ≤ z → x ≤ z) where
  Family = X → Set
  Above : Family → Family → Set
  Above feasible front = ∀ x → feasible x → Pick X (λ y → Both (front y) (x ≤ y))
  Sound : Family → Family → Set
  Sound feasible front = ∀ y → front y → feasible y
  Down : Family → Set
  Down f = ∀ x y → x ≤ y → f y → f x
  Up : Family → Set
  Up f = ∀ x y → x ≤ y → f x → f y
  meet : Family → Family → Family
  meet f g x = Both (f x) (g x)

  -- A split gives upper representatives below the input, for one constraint.
  module Step (constraint : Family) (split : X → Family)
              (safe : ∀ y z → split y z → Both (z ≤ y) (constraint z))
              (cover : ∀ x y → x ≤ y → constraint x →
                Pick X (λ z → Both (split y z) (x ≤ z))) where
    expand : Family → Family
    expand front z = Pick X (λ y → Both (front y) (split y z))
    valid : ∀ f front → Down f → Sound f front →
            Sound (meet f constraint) (expand front)
    valid f front down ok z (pick y (both member part)) with safe y z part
    ... | both below yes = both (down z y below (ok y member)) yes
    enough : ∀ f front → Above f front → Above (meet f constraint) (expand front)
    enough f front rep x (both fx cx) with rep x fx
    ... | pick y (both member below) with cover x y below cx
    ...   | pick z (both part le) = pick z (both (pick y (both member part)) le)

  prune : ∀ f front kept → Above f front → Above front kept → Above f kept
  prune f front kept rep retain x fx with rep x fx
  ... | pick y (both member xy) with retain y member
  ...   | pick z (both keep yz) = pick z (both keep (transitive x y z xy yz))

  filterUp : ∀ f front g → Up g → Above f front → Above (meet f g) (meet front g)
  filterUp f front g up rep x (both fx gx) with rep x fx
  ... | pick y (both member xy) = pick y (both (both member (up x y xy gx)) xy)

  -- A monotone projection query has the same answer on both families.
  query : ∀ f front g → Up g → Above f front → Sound f front →
          Both (Pick X (meet f g) → Pick X (meet front g))
               (Pick X (meet front g) → Pick X (meet f g))
  query f front g up rep ok = both forward backward where
    forward : Pick X (meet f g) → Pick X (meet front g)
    forward (pick x bothProof) with filterUp f front g up rep x bothProof
    ... | pick y (both hit _) = pick y hit
    backward : Pick X (meet front g) → Pick X (meet f g)
    backward (pick y (both member gy)) = pick y (both (ok y member) gy)
