{-# OPTIONS --safe --cubical --guardedness #-}
module PGAReduceRepresentative where

open import Cubical.Foundations.Prelude
import Cubical.Data.Nat as N
import Cubical.Data.Int as Z
import Agda.Builtin.Int as I
import Agda.Builtin.Equality as E
open import Agda.Builtin.Maybe
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
import PGASupportJourney as J
import PGAMarkedReflection as M
import ReflectedPGACarrier as C
open import PGARepresentativeMetric using (Common; common; NZ)
open import PGAIntegerFrameJoin using (raw; to; neg)
module V = PGAIntegerFrameJoin.V
open import Cubical.Data.Equality.Conversion using (eqToPath)

get : ∀ {A : Type} → A → Maybe A → A
get a nothing = a
get a (just b) = b
just-result : ∀ {A : Type} (P : A → Type) {a b} → P a → just a E.≡ just b → P b
just-result P {a} proof e = subst P (cong (get a) (eqToPath e)) proof

halfN-exact : ∀ n k → J.halfN n E.≡ just k → k N.+ k ≡ n
halfN-exact N.zero k = just-result (λ j → j N.+ j ≡ 0) {0} refl
halfN-exact (N.suc N.zero) k ()
halfN-exact (N.suc (N.suc n)) k e with J.halfN n in h
... | nothing = fail e where
  fail : ∀ {k} → nothing E.≡ just k → k N.+ k ≡ N.suc (N.suc n)
  fail ()
... | just l = step e where
  step : ∀ {k} → just (N.suc l) E.≡ just k → k N.+ k ≡ N.suc (N.suc n)
  step = just-result (λ k → k N.+ k ≡ N.suc (N.suc n)) (cong N.suc (N.+-suc l l ∙ cong N.suc (halfN-exact n l h)))

positive-double : ∀ n → Z.pos 2 Z.· Z.pos n ≡ Z.pos (n N.+ n)
positive-double n = sym (Z.pos·pos 2 n) ∙ cong Z.pos (cong (n N.+_) (N.+-zero n))
half-exact : ∀ x i → J.half x E.≡ just i → Z.pos 2 Z.· to i ≡ to x
half-exact (I.pos n) i e with J.halfN n in h
... | nothing = fail e where
  fail : ∀ {i} → nothing E.≡ just i → Z.pos 2 Z.· to i ≡ Z.pos n
  fail ()
... | just l = step e where
  step : ∀ {i} → just (I.pos l) E.≡ just i → Z.pos 2 Z.· to i ≡ Z.pos n
  step = just-result (λ i → Z.pos 2 Z.· to i ≡ Z.pos n) (positive-double l ∙ cong Z.pos (halfN-exact n l h))
half-exact (I.negsuc n) i e with J.halfN (N.suc n) in h
... | nothing = fail e where
  fail : ∀ {i} → nothing E.≡ just i → Z.pos 2 Z.· to i ≡ Z.negsuc n
  fail ()
... | just l = step e where
  distribute : ∀ a → Z.pos 2 Z.· (Z.- a) ≡ Z.- (Z.pos 2 Z.· a)
  distribute a = solve! ℤCommRing
  step : ∀ {i} → just (C.neg (I.pos l)) E.≡ just i → Z.pos 2 Z.· to i ≡ Z.negsuc n
  step = just-result (λ i → Z.pos 2 Z.· to i ≡ Z.negsuc n) (cong (Z.pos 2 Z.·_) (neg (I.pos l)) ∙ distribute (Z.pos l) ∙ cong (Z.-_) (positive-double l ∙ cong Z.pos (halfN-exact (N.suc n) l h)))

nz1 : NZ (Z.pos 1)
nz1 e = N.snotz (Z.injPos e)
nz2 : NZ (Z.pos 2)
nz2 e = N.snotz (Z.injPos e)
unchanged : ∀ p → Common p p
unchanged p = common (Z.pos 1) (Z.pos 1) nz1 nz1 refl

-- Orientation: a multiple of the reduced point equals the original point.
reduce-common : ∀ x y w → Common (J.reduce x y w) (M.pt x y w)
reduce-common x y w with J.half x in hx | J.half y in hy | J.half w in hw
... | just i | just j | just k = common (Z.pos 2) (Z.pos 1) nz2 nz1 (cong raw (V.xyz (coord x i hx) (coord y j hy) (coord w k hw))) where
  coord : ∀ a b → J.half a E.≡ just b → Z.pos 2 Z.· to b ≡ Z.pos 1 Z.· to a
  coord a b h = half-exact a b h ∙ sym (Z.·IdL (to a))
... | nothing | _ | _ = unchanged _
... | just _ | nothing | _ = unchanged _
... | just _ | just _ | nothing = unchanged _
