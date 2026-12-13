{-# OPTIONS --cubical --safe #-}
module SwitchAssembly where

open import Forecast using (Not)

-- Local certificates for the matched and mismatched cases of a switch.
-- A test is legal if it is safe in every block and cuts all maximum
-- N-cliques in at least one block. The marker is included in Block.
module Assembly (Word Block Test : Set) (_≈_ : Word → Word → Set)
  (Safe Cuts : Word → Word → Test → Block → Set)
  (Mirror : Word → Word → Test → Set)
  (Merge : Word → Word → Set) where

  record Pass (a x : Word) (t : Test) : Set where
    constructor pass
    field
      safe : ∀ i → Safe a x t i
      block : Block
      cuts : Cuts a x t block

  data Probe (a x : Word) : Set where
    probe : ∀ t → Pass a x t → Not (Mirror a x t) → Probe a x

  module Proof
    (closed : ∀ a x → a ≈ x → ∀ t i → Safe a x t i → Not (Cuts a x t i))
    (opened : ∀ a x → Not (a ≈ x) → Probe a x)
    (terminal : ∀ a x → (∀ t → Not (Pass a x t)) → (∀ t → Not (Mirror a x t)) → Merge a x)
    (symmetric : ∀ a x → a ≈ x → (∀ t → Not (Pass a x t)) → ∀ t → Not (Mirror a x t))
    (transfer : ∀ a x → Merge a x → ∀ t → Pass a x t → Mirror a x t) where

    privateLoss : ∀ a x → a ≈ x → Merge a x
    privateLoss a x eq = terminal a x stop (symmetric a x eq stop) where
      stop : ∀ t → Not (Pass a x t)
      stop t (pass safe i cut) = closed a x eq t i (safe i) cut

    separate : ∀ a x → Not (a ≈ x) → Not (Merge a x)
    separate a x diff eq with opened a x diff
    ... | probe t p fail = fail (transfer a x eq t p)

    module Relation (R : Word → Set) (refl : ∀ a → a ≈ a)
      (respect : ∀ a x → a ≈ x → R x → R a) where
      Fits : Word → Set
      Fits x = ∀ a → Not (R a) → Not (Merge a x)

      impose : ∀ x → R x → Fits x
      impose x rx a out = separate a x (λ eq → out (respect a x eq rx))

      exact : ∀ x → Fits x → Not (Not (R x))
      exact x f out = f x out (privateLoss x x (refl x))

      data Decision (x : Word) : Set where
        yes : R x → Decision x
        no : Not (R x) → Decision x

      recover : ∀ x → Decision x → Fits x → R x
      recover x (yes r) f = r
      recover x (no out) f with exact x f out
      ... | ()
