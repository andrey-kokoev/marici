{-# OPTIONS --cubical --safe #-}
module Restriction where
open import Embedding public

-- Index each restriction once, not once per ordering of its sites.
-- The domain is all rows. Restrict it explicitly with Allowed if needed.
module Family {n} {I : Set} (Allowed : Row n → Set) (Bad : I → Row n → Set) where
  Except : I → Row n → Set
  Except i x = Both (Allowed x) (∀ j → Bad j x → j ≡ i)

  Independent : I → Set
  Independent i = Pick (Row n) (λ x → Both (Except i x) (Bad i x))

  Redundant : I → Set
  Redundant i = ∀ x → Except i x → Not (Bad i x)

  excludes : ∀ i → Redundant i → Not (Independent i)
  excludes i redundant (pick x (both rest violation)) = redundant x rest violation

  redundant : ∀ i → Not (Independent i) → Redundant i
  redundant i no x rest violation = no (pick x (both rest violation))

  -- If a row violates exactly two distinct restrictions, deleting both
  -- admits that row even when either deletion alone preserves all solutions.
  data OneOf (i j : I) : I → Set where
    first : OneOf i j i
    second : OneOf i j j

  JointWitness : I → I → Set
  JointWitness i j = Pick (Row n) (λ x → Both (Allowed x)
    (Both (Bad i x) (Both (Bad j x) (∀ k → Bad k x → OneOf i j k))))
