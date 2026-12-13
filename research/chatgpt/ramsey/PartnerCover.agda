{-# OPTIONS --cubical --safe #-}
module PartnerCover where
open import ContactDuality using (Choice; first; second; Not)
open import Agda.Primitive using (_⊔_)

record Both {a b} (A : Set a) (B : Set b) : Set (a ⊔ b) where
  constructor both
  field left : A
        right : B
record Pick {a b} (A : Set a) (B : A → Set b) : Set (a ⊔ b) where
  constructor pick
  field value : A
        proof : B value

-- A core is the complement of an allowed opposite-color maximum.
-- Groups index the nonempty subsets of row positions. Bound j is the
-- family of upper bounds for the common neighborhood of group j.
module Projection (V I Group : Set) (uses : Group → I → Set)
                  (Core : (V → Set) → Set) (Bound : Group → (V → Set) → Set) where
  Family = V → Set
  Rows = I → Family
  Below : Family → Family → Set
  Below A B = ∀ v → A v → B v
  common : Rows → Group → Family
  common R j v = ∀ i → uses j i → R i v
  Legal : Rows → Set₁
  Legal R = ∀ j → Pick Family (λ A → Both (Bound j A) (Below (common R j) A))
  Contains : Family → Rows → Set
  Contains D R = ∀ i → Below D (R i)
  Witness : Family → Set₁
  Witness D = Pick Rows (λ R → Both (Contains D R)
    (Both (∀ i → Pick Family (λ K → Both (Core K) (Below K (R i)))) (Legal R)))
  Projected : Family → Set₁
  Projected D = Pick Rows (λ K → Both (∀ i → Core (K i))
    (∀ j → Pick Family (λ A → Both (Bound j A)
      (Both (Below (common K j) A) (Below D A)))))

  project : ∀ D → Witness D → Projected D
  project D (pick R (both hit (both cores safe))) = pick K (both certified check) where
    K : Rows
    K i with cores i
    ... | pick k _ = k
    certified : ∀ i → Core (K i)
    certified i with cores i
    ... | pick k (both ok _) = ok
    sub : ∀ i → Below (K i) (R i)
    sub i with cores i
    ... | pick k (both _ inc) = inc
    check : ∀ j → Pick Family (λ A → Both (Bound j A)
      (Both (Below (common K j) A) (Below D A)))
    check j with safe j
    ... | pick a (both ok inc) = pick a (both ok (both
      (λ v all → inc v (λ i h → sub i v (all i h)))
      (λ v dv → inc v (λ i _ → hit i v dv))))

  realize : ∀ D → (∀ v → Choice (D v) (Not (D v))) → Projected D → Witness D
  realize D decide (pick K (both certified check)) = pick R (both (λ i v → first)
    (both (λ i → pick (K i) (both (certified i) (λ v → second))) safe)) where
    R : Rows
    R i v = Choice (D v) (K i v)
    safe : Legal R
    safe j with check j
    ... | pick a (both ok (both sub hit)) = pick a (both ok inc) where
      inc : Below (common R j) a
      inc v all with decide v
      ... | first dv = hit v dv
      ... | second no = sub v each where
        each : ∀ i → uses j i → K i v
        each i h with all i h
        ... | second k = k
        ... | first dv with no dv
        ...   | ()
