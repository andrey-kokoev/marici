{-# OPTIONS --safe --cubical #-}
module PGALocalTrace where

open import Agda.Builtin.List
open import Agda.Builtin.Equality

-- Shared proof kernel. Move definitions use an instance with a CLOSED Edit type.
module Kernel {State Edit : Set} (run : Edit → State → State) (inv : Edit → Edit)
  (Enabled : Edit → State → Set)
  (back : ∀ {a s} → Enabled a s → Enabled (inv a) (run a s))
  (undo : ∀ {a s} → Enabled a s → run (inv a) (run a s) ≡ s) where
  Program = List Edit
  execute : Program → State → State
  execute [] s = s
  execute (a ∷ as) s = execute as (run a s)
  snoc : Program → Edit → Program
  snoc [] a = a ∷ []
  snoc (x ∷ xs) a = x ∷ snoc xs a
  data Trace : Program → Program → State → Set where
    end : ∀ {s} → Trace [] [] s
    step : ∀ {a as rs s} → Enabled a s → Trace as rs (run a s) →
           Trace (a ∷ as) (snoc rs (inv a)) s
  last : ∀ rs a t → execute (snoc rs a) t ≡ run a (execute rs t)
  last [] a t = refl
  last (x ∷ xs) a t = last xs a (run x t)
  exact : ∀ {as rs s} → Trace as rs s → execute rs (execute as s) ≡ s
  exact end = refl
  exact (step {a} {as} {rs} {s} ok rest) rewrite last rs (inv a) (execute as (run a s)) | exact rest = undo ok
