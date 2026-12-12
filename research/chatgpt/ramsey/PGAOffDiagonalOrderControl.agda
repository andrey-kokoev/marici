{-# OPTIONS --safe --cubical #-}
module PGAOffDiagonalOrderControl where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
import PGAOffDiagonalFinish as F
import PGAObservedGrid as G
import PGAMarkedReflection as M
module W = F.W

-- Exchange two list positions, not the points, marks or colors.
swap : W.State → W.State
swap (W.state m (p ∷ q ∷ r ∷ s ∷ a ∷ b ∷ c ∷ d ∷ []) e) = W.state m (p ∷ q ∷ r ∷ s ∷ a ∷ c ∷ b ∷ d ∷ []) e
swap t = t
parent = swap F.middle
valid : F.T.check G.four G.three parent ≡ true
valid = refl
child = F.E.grow parent
back = F.bind F.E.cut child
returned : back ≡ just F.middle
returned = refl

sixth : Maybe W.State → M.Point
sixth (just (W.state _ (_ ∷ _ ∷ _ ∷ _ ∷ _ ∷ x ∷ _) _)) = x
sixth _ = M.p
changed : M.same (sixth back) (sixth (just parent)) ≡ false
changed = refl
unchanged-test : M.same (sixth (just parent)) (sixth (just parent)) ≡ true
unchanged-test = refl

data Empty : Set where
clash : false ≡ true → Empty
clash ()
cong : ∀ {X Y : Set} (f : X → Y) {a b} → a ≡ b → f a ≡ f b
cong f refl = refl
not-returned : back ≡ just parent → Empty
not-returned e = clash (cong (λ t → M.same (sixth t) (sixth (just parent))) e)
