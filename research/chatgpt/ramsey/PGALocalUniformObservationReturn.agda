{-# OPTIONS --safe --cubical #-}
module PGALocalUniformObservationReturn where

-- A descent lemma, not a selector. The old support must be decoded
-- independently from the child. No prior relation is an input to erase.
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import Cubical.Data.Equality.Conversion as Eq
import PGAInheritedRelation as I
open import PGAAbstractJourney using (Plane; module Walk)

module Return (plane : Plane) where
  module W = Walk plane
  open Plane plane using (Point)

  inside : List Point → Point → Point → Bool
  inside xs u v with W.G.has xs u
  ... | true = W.G.has xs v
  ... | false = false

  erase : List Point → W.Rel → W.Rel
  erase xs child u v with inside xs u v
  ... | true = child u v
  ... | false = I.missing

  -- These premises refer to the forward input and the write. They do
  -- not assume an equality of decoded observation functions.
  BlankOutside : List Point → W.Rel → Set
  BlankOutside xs old = ∀ u v → inside xs u v ≡ false → old u v ≡ I.missing
  Keeps : List Point → W.Rel → W.Rel → Set
  Keeps xs old child = ∀ u v → inside xs u v ≡ true → child u v ≡ old u v

  restore : ∀ xs old child → BlankOutside xs old → Keeps xs old child → erase xs child ≡ old
  restore xs old child blank kept = Eq.pathToEq (λ i u v → Eq.eqToPath (pointwise u v) i) where
    pointwise : ∀ u v → erase xs child u v ≡ old u v
    pointwise u v with inside xs u v in eq
    ... | true = kept u v eq
    ... | false = sym (blank u v eq) where
      sym : ∀ {a b : I.Evidence} → a ≡ b → b ≡ a
      sym refl = refl

  -- Supply a child-only site/mark decoder. This lemma is independent of
  -- how the decoder works and proves no existence claim for that decoder.
  module Decode (sitesOf : W.State → List Point) (markOf : W.State → W.Mark) where
    pull : W.State → W.State
    pull t = W.state (markOf t) (sitesOf t) (erase (sitesOf t) (W.State.obs t))
    exact : ∀ m xs e t → markOf t ≡ m → sitesOf t ≡ xs →
      BlankOutside xs e → Keeps xs e (W.State.obs t) → pull t ≡ W.state m xs e
    exact .(markOf t) .(sitesOf t) e t refl refl blank kept
      rewrite restore (sitesOf t) e (W.State.obs t) blank kept = refl
