{-# OPTIONS --safe --cubical #-}
module PGAFrameNearestLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney
import ReflectedPGACarrier as C

module Theorem (π : Plane) where
  open Plane π
  open Walk π

  module Scan (test : Point → Bool) (o w : Point) where
    -- A geometric certificate: one eligible winner, strictly closer than
    -- every other eligible point in both comparison directions. Ties among
    -- the other points do not matter. No premise mentions nearest or insert.
    data Other (x : Point) : Set where
      outside : test x ≡ false → Other x
      origin : same o x ≡ true → Other x
      farther : closer o w x ≡ true → closer o x w ≡ false → Other x
    data Others : List Point → Set where
      nil : Others []
      cons : ∀ {x xs} → Other x → Others xs → Others (x ∷ xs)
    data Winner : List Point → Set where
      here : ∀ {xs} → test w ≡ true → same o w ≡ false → Others xs → Winner (w ∷ xs)
      later : ∀ {x xs} → Other x → Winner xs → Winner (x ∷ xs)

    data Loser : Min → Set where
      none : Loser empty
      lose : ∀ {y ok} → closer o w y ≡ true → Loser (best y ok)
    keep : ∀ x m → closer o w x ≡ true → Loser m → Loser (insert o x m)
    keep x empty a none = lose a
    keep x (best y ok) a (lose b) with closer o x y | closer o y x
    ... | true | _ = lose a
    ... | false | true = lose b
    ... | false | false = lose b
    tail : ∀ {xs} → Others xs → Loser (nearest test o xs)
    tail nil = none
    tail (cons {x} (outside e) t) rewrite e = tail t
    tail (cons {x} (origin e) t) with test x
    ... | false = tail t
    ... | true rewrite e = tail t
    tail (cons {x} (farther a b) t) with test x | same o x
    ... | true | false = keep x _ a (tail t)
    ... | true | true = tail t
    ... | false | _ = tail t
    take : ∀ {m} → Loser m → insert o w m ≡ best w true
    take none = refl
    take (lose e) rewrite e = refl
    wins : ∀ {xs} → Winner xs → nearest test o xs ≡ best w true
    wins (here a b t) rewrite a | b = take (tail t)
    wins (later (outside e) t) rewrite e = wins t
    wins (later {x} (origin e) t) with test x
    ... | false = wins t
    ... | true rewrite e = wins t
    wins (later {x} (farther a b) t) with test x | same o x
    ... | false | _ = wins t
    ... | true | true = wins t
    ... | true | false rewrite wins t | b | a = refl

  module Boundary (p q r s n : Point) (xs : List Point) where
    module N = Scan (perp p q p) p n
    module R = Scan (perp p q q) q r
    module S = Scan (λ z → C.and (parallel p q n z) (congruent p z q z)) n s
    recover : N.Winner xs → R.Winner xs → S.Winner xs → read p q xs ≡ just (r ∷ s ∷ n ∷ [])
    recover a b c rewrite N.wins a | R.wins b | S.wins c = refl
