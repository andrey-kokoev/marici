{-# OPTIONS --cubical --safe #-}
module SpokeBoundaryReturn where

open import ConeHistoryEight using (Vertex; c; s; red)
open import PentagonForwardMark using (Direction; north; east; south; west)
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import AbstractConeExtension using (Void)

-- The two marked spokes and their shared blue contacts in the retained seed.
p = s north
q = s south
contact : Direction → Vertex
contact north = c east
contact east = c west
contact south = s east
contact west = s west
atP : ∀ i → red p (contact i) ≡ false
atP north = refl
atP east = refl
atP south = refl
atP west = refl
atQ : ∀ i → red q (contact i) ≡ false
atQ north = refl
atQ east = refl
atQ south = refl
atQ west = refl
tie : red p q ≡ true
tie = refl

-- Capacity premise in forbidden-pattern form: no injection of the contact
-- shape plus a fresh site into the common blue neighborhood of p and q.
data Slots : Set where rim : Direction → Slots; fresh : Slots
module Return {X : Set} (edge : X → X → Bool) (keep : Vertex → X)
  (presP : ∀ i → edge (keep p) (keep (contact i)) ≡ false)
  (presQ : ∀ i → edge (keep q) (keep (contact i)) ≡ false)
  (distinct : ∀ {i j} → keep (contact i) ≡ keep (contact j) → i ≡ j) where
  Inj : (Slots → X) → Set
  Inj f = ∀ {i j} → f i ≡ f j → i ≡ j
  Capacity = ∀ f → Inj f → (∀ i → edge (keep p) (f i) ≡ false) →
             (∀ i → edge (keep q) (f i) ≡ false) → Void
  force : Capacity → ∀ x → (∀ i → keep (contact i) ≡ x → Void) →
          edge (keep p) x ≡ false → edge (keep q) x ≡ true
  force cap x new px with edge (keep q) x in qx
  ... | true = refl
  ... | false with cap f inj bp bq where
    f : Slots → X
    f (rim i) = keep (contact i)
    f fresh = x
    inj : Inj f
    inj {rim i} {rim j} h with distinct h
    ... | refl = refl
    inj {rim i} {fresh} h with new i h
    ... | ()
    inj {fresh} {rim i} h with new i (rev h) where
      rev : ∀ {a b : X} → a ≡ b → b ≡ a
      rev refl = refl
    ... | ()
    inj {fresh} {fresh} _ = refl
    bp : ∀ i → edge (keep p) (f i) ≡ false
    bp (rim i) = presP i
    bp fresh = px
    bq : ∀ i → edge (keep q) (f i) ≡ false
    bq (rim i) = presQ i
    bq fresh = qx
  ... | ()
