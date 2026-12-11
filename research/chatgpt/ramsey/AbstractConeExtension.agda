{-# OPTIONS --cubical --safe #-}
module AbstractConeExtension where

-- No carrier enumeration, arithmetic, or coordinate model.
data Void : Set where
Not : Set → Set
Not X = X → Void

data Add (X : Set) : Set where old : X → Add X; apex : Add X

-- A monochromatic clique is a list of positions of prescribed shape,
-- with the edge relation required on every pair of positions.
data Shape : Set where end : Shape; step : Shape → Shape
record Both (A B : Set) : Set where
  constructor both
  field fst : A; snd : B
open Both
record Pick (X : Set) (F : X → Set) : Set where
  constructor pick
  field vertex : X; rest : F vertex

Clique : {X : Set} → Shape → (X → Set) → (X → X → Set) → Set
data Unit : Set where unit : Unit
Clique end P R = Unit
Clique {X} (step s) P R = Pick X (λ x → Both (P x) (Clique s (λ y → Both (P y) (R x y)) R))

module Insert {X : Set} (R : X → X → Set) (link : X → Set) where
  Edge : Add X → Add X → Set
  Edge (old x) (old y) = R x y
  Edge apex (old y) = link y
  Edge (old x) apex = link x
  Edge apex apex = Void

  -- If a clique contains the apex, deleting it leaves a clique in its link.
  data Either (A B : Set) : Set where left : A → Either A B; right : B → Either A B
  restrict : (s : Shape) (P : Add X → Set) → Not (P apex) → Clique s P Edge → Clique s (λ x → P (old x)) R
  restrict end P no k = unit
  restrict (step s) P no (pick apex (both p k)) with no p
  ... | ()
  restrict (step s) P no (pick (old x) (both p k)) = pick x (both p (restrict s _ (λ q → no (fst q)) k))

  mapP : ∀ s {P Q : X → Set} → (∀ x → P x → Q x) → Clique s P R → Clique s Q R
  mapP end f k = unit
  mapP (step s) f (pick x (both p k)) = pick x (both (f x p) (mapP s (λ y q → both (f y (fst q)) (snd q)) k))

  split : ∀ s (P : Add X → Set) → Clique (step s) P Edge → Either
    (Clique (step s) (λ x → P (old x)) R)
    (Both (P apex) (Clique s (λ x → Both (P (old x)) (link x)) R))
  split s P (pick apex (both p k)) = right (both p (restrict s _ snd k))
  split end P (pick (old x) (both p k)) = left (pick x (both p unit))
  split (step s) P (pick (old x) (both p k)) with split s _ k
  ... | left r = left (pick x (both p r))
  ... | right (both q r) = right (both (fst q) (pick x (both (both p (snd q))
    (mapP s (λ y z → both (both (fst (fst z)) (snd z)) (snd (fst z))) r))))

  safe : ∀ s → Not (Clique (step s) (λ _ → Unit) R) → Not (Clique s link R)
       → Not (Clique (step s) (λ _ → Unit) Edge)
  safe s oldSafe linkSafe k with split s _ k
  ... | left r = oldSafe r
  ... | right (both p r) = linkSafe (mapP s (λ x → snd) r)
