{-# OPTIONS --cubical --safe #-}
module Embedding where
open import Extension public

-- No relabeling is implicit in equality. This is an explicit copy map.
record Copy {n m} (g : Graph n) (h : Graph m) : Set where
  field image : Site n → Site m
        injective : ∀ i j → image i ≡ image j → i ≡ j
        contacts : ∀ c i j → Edge g c i j → Edge h c (image i) (image j)
open Copy

recover : ∀ {X : Set} → X → Add X → X
recover i apex = i
recover i (old j) = j

cong : ∀ {A B : Set} (f : A → B) {x y} → x ≡ y → f x ≡ f y
cong f refl = refl

oldSite : ∀ {X : Set} (i j : X) → old i ≡ old j → i ≡ j
oldSite i j e = cong (recover i) e

parentCopy : ∀ {n} (g : Graph n) x → Copy g (add g x)
parentCopy g x = record { image = old ; injective = oldSite ; contacts = λ c i j e → e }

inherited : ∀ {n m r} {g : Graph n} {h : Graph m} → Copy g h → Legal r h → Legal r g
inherited {r = r} {g} {h} f legal c k = legal c
  (liftClique {R = Edge g c} {S = Edge h c} (image f) (contacts f c)
    (step (boundary r c)) {All} {All} (λ i p → p) k)

-- Exact height is a predicate. No maximum or Ramsey bound is assumed.
Height : ∀ {n} → Rule → Graph n → Shape → Set
Height r g t = Both (E t r g) (Not (E (step t) r g))

MaximumOrder : Rule → Shape → Set
MaximumOrder r t = Height r empty t

zeroHeight : ∀ {n} r (g : Graph n) → Saturated r g → Height r g end
zeroHeight r g s = s
