{-# OPTIONS --cubical --safe #-}
module AbstractOutsideSplit where

open import AbstractConeExtension using (Void)
open import AbstractPivotSubstitution using (Sum; inside; out)
open import AbstractTwinGrowth using (Color; red; blue)
open import Agda.Builtin.Equality

-- R is the loopless symmetric edge relation of the indicated color.
module Obstruction {X Y : Set} (R : Color → Sum X Y → Sum X Y → Set)
  (side : X → Color) (uniform : ∀ x i → R (side x) (inside i) (out x))
  (noTetra : ∀ t a b c d → R t a b → R t a c → R t a d → R t b c → R t b d → R t c d → Void) where

  record Internal (t : Color) : Set where
    constructor pair
    field i j : Y
          edge : R t (inside i) (inside j)

  link : ∀ {t} x i → side x ≡ t → R t (inside i) (out x)
  link x i refl = uniform x i

  excluded : ∀ t → Internal t → ∀ x y → side x ≡ t → side y ≡ t → R t (out x) (out y) → Void
  excluded t (pair i j e) x y sx sy xy = noTetra t _ _ _ _ e (link x i sx) (link y i sy) (link x j sx) (link y j sy) xy

  -- Each outside red edge has a blue-side endpoint. This contradicts
  -- a second disjoint red edge if all cross edges between them are blue.
  endpoint : Internal red → ∀ x y → R red (out x) (out y) →
    (side x ≡ blue → Void) → (side y ≡ blue → Void) → Void
  endpoint r x y xy fx fy with side x in sx | side y in sy
  ... | blue | _ = fx refl
  ... | red | blue = fy refl
  ... | red | red = excluded red r x y sx sy xy

  noMatching : Internal red → Internal blue → ∀ a b c d →
    R red (out a) (out b) → R red (out c) (out d) →
    R blue (out a) (out c) → R blue (out a) (out d) →
    R blue (out b) (out c) → R blue (out b) (out d) → Void
  noMatching r u a b c d ab cd ac ad bc bd = endpoint r a b ab
    (λ sa → endpoint r c d cd (λ sc → excluded blue u a c sa sc ac) (λ sd → excluded blue u a d sa sd ad))
    (λ sb → endpoint r c d cd (λ sc → excluded blue u b c sb sc bc) (λ sd → excluded blue u b d sb sd bd))
