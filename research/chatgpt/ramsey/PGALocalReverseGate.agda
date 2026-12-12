{-# OPTIONS --safe --cubical #-}
module PGALocalReverseGate where

import PGALocalTrace as T
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)

-- A primitive writes one named component of the live state. Pure reads
-- are not steps. This closed list admits only the two frame-site edits;
-- neither is a complete grid move. No constructor takes an Op.
module Gate (π : Plane) (origin tip : Plane.Point π) where
  module W = Walk π
  open W using (State; state)
  data Edit : Set where seed unseed extend retract : Edit
  run : Edit → State → State
  run seed (state m [] e) = state m (origin ∷ []) e
  run unseed (state m (x ∷ []) e) = state m [] e
  run extend (state m (x ∷ []) e) = state m (x ∷ tip ∷ []) e
  run retract (state m (x ∷ y ∷ []) e) = state m (x ∷ []) e
  run _ s = s
  inv : Edit → Edit
  inv seed = unseed
  inv unseed = seed
  inv extend = retract
  inv retract = extend
  -- No default branch of run is an admitted step. Deletion requires
  -- the exact frame point that its declared inverse can restore.
  data Enabled : Edit → State → Set where
    empty : ∀ {m e} → Enabled seed (state m [] e)
    seeded : ∀ {m e} → Enabled unseed (state m (origin ∷ []) e)
    single : ∀ {m x e} → Enabled extend (state m (x ∷ []) e)
    second : ∀ {m x e} → Enabled retract (state m (x ∷ tip ∷ []) e)
  back : ∀ {a s} → Enabled a s → Enabled (inv a) (run a s)
  back empty = seeded
  back seeded = empty
  back single = second
  back second = single
  undo : ∀ {a s} → Enabled a s → run (inv a) (run a s) ≡ s
  undo empty = refl
  undo seeded = refl
  undo single = refl
  undo second = refl

  open T.Kernel run inv Enabled back undo public
