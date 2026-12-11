{-# OPTIONS --safe --cubical #-}
module PGAConditionalFan where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import PGAPremiseTransport as P
import PGAInheritedRelation as I
import PGAHingeObstruction as H
import PGARootProjection as R
import PGAMarkedReflection as M

-- Two more fours share the unresolved mark-length premise. Construct the
-- other sites from the seed: reflect the root across each of two hinges.
u = M.mirror (M.join M.s M.a) M.p
v = M.mirror (M.join M.r M.s) M.p

module Consequences (r : M.Point → M.Point → Bool)
  (extends : ∀ i j → R.Peak.relation i j ≡ I.yes → r i j ≡ true)
  (ban : ∀ i j k l → P.Four.distinct M.same i j k l ≡ true → r i j ≡ true →
     r i k ≡ true → r i l ≡ true → r j k ≡ true → r j l ≡ true → r k l ≡ true → H.Empty) where
  module Base = P.Sound r extends ban
  -- For each additional four, supply the same hypothetical premise but
  -- discharge the four known premises directly from the live peak.
  left : r P.b P.y ≡ true → r u P.y ≡ false
  left h = H.flip-law true _ (ban M.p P.b u P.y refl (extends _ _ refl)
    (extends _ _ refl) (extends _ _ refl) (extends _ _ refl) h)
  right : r P.b P.y ≡ true → r P.b v ≡ false
  right h = H.flip-law true _ (λ z → ban M.p P.b P.y v refl (extends _ _ refl)
    (extends _ _ refl) (extends _ _ refl) h z (extends _ _ refl))

  fan : r P.b P.y ≡ true → (r P.x P.y ∷ r u P.y ∷ r P.b v ∷ []) ≡
                            (false ∷ false ∷ false ∷ [])
  fan h rewrite Base.first-implies h | left h | right h = refl
