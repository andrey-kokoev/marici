{-# OPTIONS --cubical --safe #-}
module DemandBasis where

open import Forecast using (Rule; Shape; Site; Color; Graph; Plan; Accept; Both; Clique; Edge; Not; module Insert; All)
open import MaskedClique using (module Analysis)
open Both

-- At each grade retain only cofinal masks. Different demands of one
-- plan can be covered by different passing plans, even of different lengths.
module Basis (r : Rule) (n : Shape) where
  open Analysis r
  Mask = Site n → Set
  Table = Color → Shape → Mask → Set₁

  _⊆_ : Mask → Mask → Set
  P ⊆ Q = ∀ i → P i → Q i

  data Live (g : Graph n) (c : Color) (s : Shape) (P : Mask) : Set₁ where
    fromPlan : ∀ {t} (p : Plan n t) → Accept r g p → Demand p c s P → Live g c s P

  data Larger (T : Table) (c : Color) (s : Shape) (P : Mask) : Set₁ where
    above : ∀ {Q} → P ⊆ Q → T c s Q → Larger T c s P

  record Represents (g : Graph n) (T : Table) : Set₁ where
    field
      real : ∀ c s P → T c s P → Live g c s P
      cover : ∀ c s P → Live g c s P → Larger T c s P

  Clears : Table → Graph n → Set₁
  Clears T h = ∀ c s P → T c s P → Not (Clique s P (Edge h c))

  Includes : Graph n → Graph n → Set
  Includes g h = ∀ t (p : Plan n t) → Accept r g p → Accept r h p

  module Exact (g : Graph n) (T : Table) (rep : Represents g T) where
    open Represents rep

    recognized : ∀ {t} (p : Plan n t) → Accept r g p →
      ∀ c s P → Demand p c s P → Larger T c s P
    recognized p a c s P d = cover c s P (fromPlan p a d)

    accept : ∀ {t} (p : Plan n t) →
      (∀ c s P → Demand p c s P → Larger T c s P) → Accept r g p
    accept p fits = complete g p clear where
      clear : ∀ c s P → Demand p c s P → Not (Clique s P (Edge g c))
      clear c s P d b with fits c s P d
      ... | above {Q} sub e with real c s Q e
      ...   | fromPlan q a witness = conflict g witness a
        (Insert.mapP (Edge g c) All s {P} {Q} sub b)

    needed : ∀ h → Includes g h → Clears T h
    needed h incl c s P entry with real c s P entry
    ... | fromPlan p a d = conflict h d (incl _ p a)

    enough : ∀ h → Clears T h → Includes g h
    enough h safe t p a = complete h p check where
      check : ∀ c s P → Demand p c s P → Not (Clique s P (Edge h c))
      check c s P d b with cover c s P (fromPlan p a d)
      ... | above {Q} sub entry = safe c s Q entry
        (Insert.mapP (Edge h c) All s {P} {Q} sub b)

    dominate : ∀ h U → Represents h U → Includes g h →
      ∀ c s P → T c s P → Larger U c s P
    dominate h U other incl c s P e with real c s P e
    ... | fromPlan p a d = Represents.cover other c s P (fromPlan p (incl _ p a) d)

    transfer : ∀ h U → Represents h U →
      (∀ c s P → T c s P → Larger U c s P) → Includes g h
    transfer h U other dom = enough h safe where
      safe : Clears T h
      safe c s P e b with dom c s P e
      ... | above {Q} sub u with Represents.real other c s Q u
      ...   | fromPlan p a d = conflict h d a (Insert.mapP (Edge h c) All s {P} {Q} sub b)
