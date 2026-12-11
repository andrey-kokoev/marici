{-# OPTIONS --cubical --safe #-}
module AbstractDiagonalBoundary where

open import AbstractConeExtension using (Void; Unit; unit)

data Color : Set where red blue : Color
opp : Color → Color
opp red = blue
opp blue = red
same : Color → Color → Set
same red red = Unit
same blue blue = Unit
same red blue = Void
same blue red = Void

-- A and B are the two banks at a pivot. Read one forbidden color at a time.
-- Only the bank graphs are inputs to the constraints on the blank panel.
module Panel {A B : Set} (k : Color) (left : A → A → Color) (right : B → B → Color) where
  -- A monochrome internal edge in each bank forbids a full cross rectangle.
  Rect : (A → B → Color) → Set
  Rect f = ∀ a c b d → same k (left a c) → same k (right b d) →
    same k (f a b) → same k (f a d) → same k (f c b) → same k (f c d) → Void
  -- A triangle in the far bank forbids an entire monochrome fan.
  Fan : (A → B → Color) → Set
  Fan f = ∀ a b c d → same k (right b c) → same k (right b d) → same k (right c d) →
    same k (f a b) → same k (f a c) → same k (f a d) → Void

  force : ∀ t → (same k t → Void) → same (opp k) t
  force t no = aux k t no where
    aux : ∀ s t → (same s t → Void) → same (opp s) t
    aux red red n = n unit
    aux red blue _ = unit
    aux blue red _ = unit
    aux blue blue n = n unit

  corner : ∀ f → Rect f → ∀ a c b d → same k (left a c) → same k (right b d) →
    same k (f a b) → same k (f a d) → same k (f c b) → same (opp k) (f c d)
  corner f law a c b d ac bd ab ad cb = force _ (law a c b d ac bd ab ad cb)

  spoke : ∀ f → Fan f → ∀ a b c d → same k (right b c) → same k (right b d) → same k (right c d) →
    same k (f a b) → same k (f a c) → same (opp k) (f a d)
  spoke f law a b c d bc bd cd ab ac = force _ (law a b c d bc bd cd ab ac)
