{-# OPTIONS --cubical --safe #-}
module PartnerFuture where
open import ContactDuality using (Both; both; Pick; pick; Not; Choice; first; second)

-- A test records the current right assignment and the whole proposed history.
-- Allowed does not depend on which left assignment we compare.
module Tests (State Test : Set) (Allowed : Test → Set) (Pass : State → Test → Set) where
  Refines : State → State → Set
  Refines s t = ∀ p → Allowed p → Pass s p → Pass t p
  Equal : State → State → Set
  Equal s t = Both (Refines s t) (Refines t s)

  -- Pull a comparison back along any common prefix or restriction of tests.
  module Prefix (Suffix : Set) (append : Suffix → Test) (allowed : Suffix → Set)
                (admitted : ∀ q → allowed q → Allowed (append q)) where
    residual : ∀ s t → Equal s t → ∀ q → allowed q →
      Both (Pass s (append q) → Pass t (append q))
           (Pass t (append q) → Pass s (append q))
    residual s t (both f g) q ok = both (f _ (admitted q ok)) (g _ (admitted q ok))

  -- Probes record an old subset, color and fresh block size. Realize can
  -- include the right assignment. Smaller demands use the same witness.
  module Basis (Probe : Set) (Realize : Probe → Test → Set) where
    Exposed : State → Probe → Set
    Exposed s d = Pick Test (λ p → Both (Allowed p) (Both (Realize d p) (Pass s p)))
    Includes : State → State → Set
    Includes s t = ∀ d → Exposed s d → Exposed t d

    sound : ∀ s t → Refines s t → Includes s t
    sound s t f d (pick p (both ok (both r yes))) =
      pick p (both ok (both r (f p ok yes)))

    -- A failing clique supplies a demand that no accepted test can realize
    -- on the failing side. The graph-specific extraction is a hypothesis.
    Separates : State → State → Set
    Separates s t = ∀ p → Allowed p → Pass s p → Not (Pass t p) →
      Pick Probe (λ d → Both (Exposed s d) (Not (Exposed t d)))

    complete : ∀ s t → Separates s t →
      (∀ p → Choice (Pass t p) (Not (Pass t p))) → Includes s t → Refines s t
    complete s t extract decide inc p ok yes with decide p
    ... | first pass = pass
    ... | second no with extract p ok yes no
    ...   | pick d (both seen impossible) with impossible (inc d seen)
    ...     | ()
