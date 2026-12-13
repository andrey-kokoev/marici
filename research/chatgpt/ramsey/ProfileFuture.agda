{-# OPTIONS --cubical --safe #-}
module ProfileFuture where
open import ContactDuality using (Both; both; Pick; pick)

-- A test is a demand and a multiset of remaining core choices, ordered by
-- inclusion in both coordinates. Predicates avoid equality of representations.
module Basis (Test : Set) (_≤_ : Test → Test → Set)
             (refl≤ : ∀ x → x ≤ x)
             (trans≤ : ∀ x y z → x ≤ y → y ≤ z → x ≤ z) where
  Family = Test → Set
  Sub : Family → Family → Set
  Sub f g = ∀ x → f x → g x
  Fails : Family → Family
  Fails b x = Pick Test (λ y → Both (b y) (y ≤ x))
  Least : Family → Family
  Least f x = Both (f x) (∀ y → f y → y ≤ x → x ≤ y)
  Reduced : Family → Set
  Reduced b = ∀ x y → b x → b y → y ≤ x → x ≤ y

  -- A reduced basis represents precisely the least failures, up to mutual ≤.
  minimal : ∀ b → Reduced b → Sub b (Least (Fails b))
  minimal b red x bx = both (pick x (both bx (refl≤ x))) check where
    check : ∀ y → Fails b y → y ≤ x → x ≤ y
    check y (pick z (both bz zy)) yx =
      trans≤ x z y (red x z bx bz (trans≤ z y x zy yx)) zy

  recover : ∀ f b → Sub f (Fails b) → Sub (Fails b) f →
            ∀ x → Least f x → Pick Test (λ y → Both (b y) (Both (y ≤ x) (x ≤ y)))
  recover f b sound valid x (both fx least) with sound x fx
  ... | pick y (both by yx) = pick y (both by (both yx
      (least y (valid y (pick y (both by (refl≤ y)))) yx)))

  lift : ∀ a b → Sub a (Fails b) → Sub (Fails a) (Fails b)
  lift a b inc x (pick y (both ay yx)) with inc y ay
  ... | pick z (both bz zy) = pick z (both bz (trans≤ z y x zy yx))

  -- Prefix adds one core, residual subtracts one required copy if present.
  -- The child test type can enforce the shorter remaining horizon.
  module Step (Child : Set) (_⊑_ : Child → Child → Set) (prefix : Child → Test)
              (residual : Test → Child → Set)
              (take : ∀ b x → b ≤ prefix x → Pick Child (λ y → Both (residual b y) (y ⊑ x)))
              (put : ∀ b y x → residual b y → y ⊑ x → b ≤ prefix x) where
    Next : Family → Child → Set
    Next a y = Pick Test (λ b → Both (a b) (residual b y))
    Hit : Family → Child → Set
    Hit a x = Pick Child (λ y → Both (Next a y) (y ⊑ x))
    forward : ∀ a x → Fails a (prefix x) → Hit a x
    forward a x (pick b (both ab below)) with take b x below
    ... | pick y (both r le) = pick y (both (pick b (both ab r)) le)
    backward : ∀ a x → Hit a x → Fails a (prefix x)
    backward a x (pick y (both (pick b (both ab r)) le)) = putBack where
      putBack : Fails a (prefix x)
      putBack = pick b (both ab (put b y x r le))
