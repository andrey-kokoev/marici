{-# OPTIONS --cubical --safe #-}
module ProfileInterface where
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
open import Agda.Builtin.Equality using (_≡_; refl)
open import ContactDuality using (Both; both; Pick; pick; Choice; first; second; Not)

cap : Nat → Nat → Nat
cap zero x = zero
cap (suc k) zero = zero
cap (suc k) (suc x) = suc (cap k x)

-- Saturation before adding a future contribution preserves the final score.
add-cap : ∀ k x v → cap k (cap k x + v) ≡ cap k (x + v)
add-cap zero x v = refl
add-cap (suc k) zero v = refl
add-cap (suc k) (suc x) v rewrite add-cap k x v = refl

module Compare (Suffix Score : Set) (encode : Suffix → Score)
               (left right : Suffix → Set) (L R : Score → Set)
               (packL : ∀ x → left x → L (encode x))
               (readL : ∀ x → L (encode x) → left x)
               (packR : ∀ x → right x → R (encode x))
               (readR : ∀ x → R (encode x) → right x) where
  Same : Set → Set → Set
  Same A B = Both (A → B) (B → A)
  Reach : Score → Set
  Reach s = Pick Suffix (λ x → encode x ≡ s)
  Direct = ∀ x → Same (left x) (right x)
  Compressed = ∀ s → Reach s → Same (L s) (R s)

  compress : Direct → Compressed
  compress agree .(encode x) (pick x refl) with agree x
  ... | both f g = both (λ l → packR x (f (readL x l))) (λ r → packL x (g (readR x r)))

  expand : Compressed → Direct
  expand agree x with agree (encode x) (pick x refl)
  ... | both f g = both (λ l → readR x (f (packL x l))) (λ r → readL x (g (packR x r)))

  Diff : Set → Set → Set
  Diff A B = Choice (Both A (Not B)) (Both B (Not A))
  witness : ∀ s → Reach s → Diff (L s) (R s) → Pick Suffix (λ x → Diff (left x) (right x))
  witness .(encode x) (pick x refl) (first (both l no)) =
    pick x (first (both (readL x l) (λ r → no (packR x r))))
  witness .(encode x) (pick x refl) (second (both r no)) =
    pick x (second (both (readR x r) (λ l → no (packL x l))))
