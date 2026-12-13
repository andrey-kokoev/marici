{-# OPTIONS --cubical --safe #-}
module ObstructionProjection where

open import Forecast using (Rule; Shape; Site; Plan; Row; Color; Graph; step; next; Accept; Not; Clique; Edge; Both; both)
open import MaskedClique using (module Analysis)
open import ConstructionMemory using (module History)
open import SignedRecovery using (module Tests)
open Both

-- A successful suffix on g can expose an obstruction on h. Pull the
-- obstruction all the way back to the old labels, not just to the child.
module Prefix (r : Rule) (n : Shape) where
  open History r n
  open Analysis r
  open Tests r using (decide; passes; fails; hit)

  module Pull where
    -- Demand at the endpoint, pulled through the specified history.
    Trace : ∀ {k t} → Run k → Plan k t → Color → Shape → (Site n → Set) → Set₁
    Trace start w = Demand w
    Trace (extend u x) w = Trace u (next x w)

    -- Induct on the history with a variable suffix.
    sound : ∀ {t k c s P} (u : Run k) (w : Plan k t) g → Trace u w c s P →
      Accept r (result u g) w → Not (Clique s P (Edge g c))
    sound start w g = conflict g
    sound (extend u x) w g = sound u (next x w) g

    full : ∀ {t k} (u : Run k) (w : Plan k t) g →
      (∀ c s P → Trace u w c s P → Not (Clique s P (Edge g c))) → Accept r (result u g) w
    full start w g = complete g w
    full (extend u x) w g = full u (next x w) g

    data Obstruction {m t} (p : Run m) (q : Plan m t) (g : Graph n) : Set₁ where
      found : ∀ {c s P} → Trace p q c s P → Clique s P (Edge g c) → Obstruction p q g

    extract : ∀ {m t} (p : Run m) (q : Plan m t) g →
      Not (Accept r (result p g) q) → Obstruction p q g
    extract start q g reject with decide g q
    ... | fails (hit d b) = found d b
    ... | passes a with reject a
    ...   | ()
    extract (extend u x) q g reject with extract u (next x q) g reject
    ... | found d b = found d b

    Covered : ∀ {m t} → Run m → Plan m t → Graph n → Graph n → Set₁
    Covered p q g h = Accept r (result p g) q →
      ∀ c s P → Trace p q c s P → Not (Clique s P (Edge h c))

  open Pull using (Obstruction; found; sound; extract)

  -- Each obstruction on one side needs some obstruction on the other.
  -- The color, order, old region and witness clique may all change.
  Matched : ∀ {m} → Run m → Graph n → Graph n → Set₁
  Matched {m} p g h = ∀ t (q : Plan m t) → Obstruction p q g → Obstruction p q h

  match : ∀ {m} (p : Run m) g h → Kernel p g h → Matched p g h
  match p g h eq t q (found d b) = extract p q h (λ a → sound p q g d (snd (eq t q) a) b)

  transfer : ∀ {m} (p : Run m) g h → Matched p h g → ∀ t (q : Plan m t) →
    Accept r (result p g) q → Accept r (result p h) q
  transfer p g h f t q a = Pull.full p q h blocked where
    blocked : ∀ c s P → Pull.Trace p q c s P → Not (Clique s P (Edge h c))
    blocked c s P d b with f t q (found d b)
    ... | found e k = sound p q g e a k

  NoWitness : ∀ {m} → Run m → Graph n → Graph n → Set₁
  NoWitness {m} p g h = ∀ t (q : Plan m t) → Pull.Covered p q g h

  necessary : ∀ {m} (p : Run m) g h → Kernel p g h → NoWitness p g h
  necessary p g h eq t q a c s P d = Pull.sound p q h d (fst (eq t q) a)
  reverse : ∀ {m} (p : Run m) g h → Kernel p g h → NoWitness p h g
  reverse p g h eq t q a c s P d = Pull.sound p q g d (snd (eq t q) a)
  sufficient : ∀ {m} (p : Run m) g h → NoWitness p g h → NoWitness p h g → Kernel p g h
  sufficient p g h gh hg t q = both (λ a → Pull.full p q h (gh t q a))
    (λ a → Pull.full p q g (hg t q a))
