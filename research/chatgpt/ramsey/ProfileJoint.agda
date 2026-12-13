{-# OPTIONS --cubical --safe #-}
module ProfileJoint where
open import ContactDuality using (Both; both; Pick; pick)

Same : Set → Set → Set
Same X Y = Both (X → Y) (Y → X)

chain : ∀ {X Y Z} → Same X Y → Same Y Z → Same X Z
chain (both f g) (both h k) = both (λ x → h (f x)) (λ z → g (k z))

swap : ∀ {X Y} → Same X Y → Same Y X
swap (both f g) = both g f

module Cut (Row Col : Set) (hit : Row → Col → Set) where
  Rows : Row → Row → Set
  Rows x y = ∀ u → Same (hit x u) (hit y u)
  Cols : Col → Col → Set
  Cols u v = ∀ x → Same (hit x u) (hit x v)

  -- The relation is constant on each product of row and column classes.
  rectangle : ∀ x y u v → Rows x y → Cols u v → Same (hit x u) (hit y v)
  rectangle x y u v rows cols = chain (rows u) (cols y)

  -- Duplicate rows cannot distinguish new columns, and conversely.
  module Representatives (I J : Set) (row : I → Row) (col : J → Col)
         (coverR : ∀ x → Pick I (λ i → Rows x (row i)))
         (coverC : ∀ u → Pick J (λ j → Cols u (col j))) where
    recoverRows : ∀ x y → (∀ j → Same (hit x (col j)) (hit y (col j))) → Rows x y
    recoverRows x y agree u with coverC u
    ... | pick j eq = chain (eq x) (chain (agree j) (swap (eq y)))

    recoverCols : ∀ u v → (∀ i → Same (hit (row i) u) (hit (row i) v)) → Cols u v
    recoverCols u v agree x with coverR x
    ... | pick i eq = chain (eq u) (chain (agree i) (swap (eq v)))

  -- A probe is a retained column. If it is already constant within each
  -- current block, skipping it leaves the induced equivalence unchanged.
  Agree : (Col → Set) → Row → Row → Set
  Agree probes x y = ∀ u → probes u → Same (hit x u) (hit y u)

  skip : ∀ probes u → (∀ x y → Agree probes x y → Same (hit x u) (hit y u)) →
         ∀ x y → Agree probes x y → Both (Agree probes x y) (Same (hit x u) (hit y u))
  skip probes u fixed x y a = both a (fixed x y a)

  module Refinement (probes seen : Col → Set)
         (included : ∀ u → probes u → seen u)
         (complete : ∀ x y → Agree probes x y → Agree seen x y) where
    -- Appending the same column to both lists preserves completeness.
    extend : ∀ u x y → Both (Agree probes x y) (Same (hit x u) (hit y u)) →
                      Both (Agree seen x y) (Same (hit x u) (hit y u))
    extend u x y (both prev now) = both (complete x y prev) now

    restrict : ∀ x y → Agree seen x y → Agree probes x y
    restrict x y a u p = a u (included u p)
