{-# OPTIONS --safe --cubical #-}
module PGAPremiseTransport where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import PGAMarkedReflection as M
import PGAMarkPerspectives as V
import PGARootProjection as R
import PGAInheritedRelation as I
import PGAHingeObstruction as H
import ReflectedPGACarrier as C

-- Certificate for a transported four. Keep the two operands and the two
-- witnesses separate; test each premise in its receiving frame. This
-- needs no enumeration of alternative fours or completion of the relation.
module Four {X : Set} (eq : X → X → Bool) (a b x y : X) where
  distinct = C.and (apart a b) (C.and (apart a x) (C.and (apart a y)
    (C.and (apart b x) (C.and (apart b y) (apart x y))))) where
    apart : X → X → Bool
    apart i j = H.not (eq i j)
  premises : (X → X → I.Evidence) → List I.Evidence
  premises r = r a b ∷ r a x ∷ r a y ∷ r b x ∷ r b y ∷ []
  conclude : (X → X → I.Evidence) → I.Evidence
  conclude r with distinct
  ... | true = H.infer (r a b) (r a x) (r a y) (r b x) (r b y)
  ... | false = I.missing

-- Obtain both outside operands by reflecting their seed sources. Rebuild
-- the same witness in the reversed boundary order (q,p,a,s,r).
a = M.s
b = M.a
x = M.mirror (M.join M.a M.p) a
y = M.mirror (M.join M.r M.s) b
a′ = M.s
b′ = M.r
x′ = M.mirror (M.join M.r M.q) a′
y′ = M.mirror (M.join M.a M.s) b′
module F = Four M.same a b x y
module B = Four M.same a′ b′ x′ y′

-- Check the actual source evidence, before any use of the four-site rule.
module S = I.S.Top
module D = V.BackSeed.Top
witness′ : B.premises D.relation ≡ I.yes ∷ I.yes ∷ I.yes ∷ I.yes ∷ I.yes ∷ []
witness′ = refl
witness : F.premises S.relation ≡ I.yes ∷ I.yes ∷ I.yes ∷ I.yes ∷ I.missing ∷ []
witness = refl
accepted : B.conclude D.relation ≡ I.no
accepted = refl
withheld : F.conclude R.Peak.relation ≡ I.missing
withheld = refl
metric-failure : I.sameLength M.q M.p b′ y′ ∷ I.sameLength M.p M.q b y ∷ [] ≡ true ∷ false ∷ []
metric-failure = refl

-- Strongest direct conclusion from these four surviving premises: a
-- clause, not a value. The two unresolved edges are precisely the two
-- reverse-only predictions. A positive result on either excludes the other.
module Sound (r : M.Point → M.Point → Bool)
  (extends : ∀ u v → R.Peak.relation u v ≡ I.yes → r u v ≡ true)
  (ban : ∀ i j k l → Four.distinct M.same i j k l ≡ true → r i j ≡ true →
     r i k ≡ true → r i l ≡ true → r j k ≡ true → r j l ≡ true → r k l ≡ true → H.Empty) where
  cannot-both : r b y ≡ true → r x y ≡ true → H.Empty
  cannot-both = ban a b x y refl (extends a b refl) (extends a x refl)
    (extends a y refl) (extends b x refl)
  first-implies : r b y ≡ true → r x y ≡ false
  first-implies h = H.flip-law true _ (cannot-both h)
  second-implies : r x y ≡ true → r b y ≡ false
  second-implies h = H.flip-law true _ (λ z → cannot-both z h)
