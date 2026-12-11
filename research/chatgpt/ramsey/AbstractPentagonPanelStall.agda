{-# OPTIONS --cubical --safe #-}
module AbstractPentagonPanelStall where

open import AbstractConeExtension using (Void)
open import AbstractDiagonalBoundary using (Color; red; blue)
open import Agda.Builtin.Equality

-- Ports are the two rim contacts in a bank. Extra sites have blank cross-links.
data Port (X : Set) : Set where near far : Port X; extra : X → Port X
module Rim {X Y : Set} where
  data Known : Color → Port X → Port Y → Set where
    nn : Known red near near
    ff : Known red far far
    nf : Known blue near far
    fn : Known blue far near

  -- Total lookup only on the two rim ports is needed; the dummy value at
  -- extra cannot be used, since Known has no witness there.
  mate : ∀ {S T} → Color → Port S → Port T
  mate red near = near
  mate red far = far
  mate blue near = far
  mate blue far = near
  mate _ (extra _) = near
  target : ∀ {k a b} → Known k a b → mate k a ≡ b
  target nn = refl
  target ff = refl
  target nf = refl
  target fn = refl
  source : ∀ {k a b} → Known k a b → mate k b ≡ a
  source nn = refl
  source ff = refl
  source nf = refl
  source fn = refl
  common : ∀ {T : Set} {s u v : T} → s ≡ u → s ≡ v → u ≡ v
  common refl q = q
  row : ∀ {k a b d} → Known k a b → Known k a d → b ≡ d
  row p q = common (target p) (target q)
  col : ∀ {k a c b} → Known k a b → Known k c b → a ≡ c
  col p q = common (source p) (source q)

  -- The two contacts of a fan must be different triangle vertices.
  noRowFan : ∀ {k a b d} → (b ≡ d → Void) → Known k a b → Known k a d → Void
  noRowFan diff ab ad = diff (row ab ad)
  noColFan : ∀ {k a c b} → (a ≡ c → Void) → Known k a b → Known k c b → Void
  noColFan diff ab cb = diff (col ab cb)

  -- Any three corners include a full row (rename the corners if needed).
  noCorner : ∀ {k a c b d} → (b ≡ d → Void) → Known k a b → Known k a d → Known k c b → Void
  noCorner diff ab ad cb = noRowFan diff ab ad
