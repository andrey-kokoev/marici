{-# OPTIONS --cubical --safe #-}
module QuartetAnchorObstruction where

open import Agda.Builtin.Equality

data Empty : Set where

-- An anchor is a property of a guest's inherited row; no numbering or
-- equality test for the guest set is needed.
module Anchor {G : Set} (A : G → Set) where
  data Hit (p q r s : G) : Set where
    first : A p → Hit p q r s
    second : A q → Hit p q r s
    third : A r → Hit p q r s
    fourth : A s → Hit p q r s

  miss : ∀ {p q r s} → (A p → Empty) → (A q → Empty) → (A r → Empty) → (A s → Empty) → Hit p q r s → Empty
  miss f g h i (first a) = f a
  miss f g h i (second a) = g a
  miss f g h i (third a) = h a
  miss f g h i (fourth a) = i a

  -- All deletions of a legal family are legal. Select the anchor once,
  -- then take the face omitting it. Its anchor cannot be a second guest.
  module _ (unique : ∀ {x y} → A x → A y → x ≡ y) where
    exclude : ∀ {p q r s t} → (p ≡ q → Empty) → (p ≡ r → Empty) → (p ≡ s → Empty) → (p ≡ t → Empty) → A p → Hit q r s t → Empty
    exclude pq pr ps pt a = miss (λ b → pq (unique a b)) (λ b → pr (unique a b)) (λ b → ps (unique a b)) (λ b → pt (unique a b))
