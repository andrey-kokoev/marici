{-# OPTIONS --safe --cubical #-}
module PGAMixedCapacity where

open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
import PGAMarkedReflection as M
import PGARootProjection as R
import PGAInheritedRelation as I
import PGAHingeObstruction as H
import ReflectedPGACarrier as C

-- Five candidate sites, all obtained from the seed or a single mirror.
new = M.mirror (M.join M.a M.p) M.q
up = M.mirror (M.join M.s M.a)
slant = M.mirror (M.join M.r M.s)
sites = M.q ∷ up M.p ∷ up M.q ∷ slant M.p ∷ new ∷ []
distinct : List M.Point → Bool
distinct [] = true
distinct (x ∷ xs) = C.and (H.not (M.contains xs x)) (distinct xs)
checked : C.and (distinct (M.p ∷ M.s ∷ sites)) (M.all M.peak sites) ≡ true
checked = refl
openEdge : R.Peak.relation M.s new ≡ I.missing
openEdge = refl

-- Capacity lemma used here: no five distinct sites have pattern (+,-)
-- at a fixed pair of distinct sites in a total 17-site relation with no
-- uniform four. See the double count in PGACommonCapacity.md.
ones = true ∷ true ∷ true ∷ true ∷ true ∷ []
zeros = false ∷ false ∷ false ∷ false ∷ false ∷ []
module Deduce (r : M.Point → M.Point → Bool)
  (yes : ∀ x y → R.Peak.relation x y ≡ I.yes → r x y ≡ true)
  (no : ∀ x y → R.Peak.relation x y ≡ I.no → r x y ≡ false)
  (cap : M.map (r M.p) sites ≡ ones → M.map (r M.s) sites ≡ zeros → H.Empty) where
  positive : r M.s new ≡ true
  positive = H.flip-law false _ impossible where
    impossible : r M.s new ≡ false → H.Empty
    impossible h = cap posRow negRow where
      posRow : M.map (r M.p) sites ≡ ones
      posRow rewrite yes M.p M.q refl | yes M.p (up M.p) refl | yes M.p (up M.q) refl
                   | yes M.p (slant M.p) refl | yes M.p new refl = refl
      negRow : M.map (r M.s) sites ≡ zeros
      negRow rewrite no M.s M.q refl | no M.s (up M.p) refl | no M.s (up M.q) refl
                   | no M.s (slant M.p) refl | h = refl
