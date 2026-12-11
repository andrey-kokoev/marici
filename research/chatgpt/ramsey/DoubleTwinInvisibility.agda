{-# OPTIONS --cubical --safe #-}
module DoubleTwinInvisibility where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import SewnCornerSpoke as S
import RetainedTourDouble as D
import TipBankContinuation as T
import OpenedBoundaryBank as O
import PairForwardSeed as P

-- These lemmas compare the two contacts to a matched pair. The right
-- sheet identity uses the source in reverse order; symmetric checks it.
edge : (S.Site → Bool) → D.Site → D.Site → Bool
edge f (D.left x) (D.right y) with T.eq x y
... | true = f x
... | false = S.not (D.source x y)
edge f (D.right y) (D.left x) with T.eq x y
... | true = f x
... | false = S.not (D.source x y)
edge f a b = D.edge a b

-- The two sheet orders of the source agree, so this individual
-- obstruction applies from the left sheet as well as from the right.
symmetric : O.every S.sites (λ x → O.every S.sites (λ y → P.iff (D.source x y) (D.source y x))) ≡ true
symmetric = refl
otherLeft : ∀ f x y → T.eq y x ≡ false → edge f (D.left y) (D.right x) ≡ S.not (edge f (D.left y) (D.left x))
otherLeft f x y h rewrite h = refl
otherRight : ∀ f x y → T.eq x y ≡ false → edge f (D.right y) (D.left x) ≡ S.not (edge f (D.right x) (D.right y))
otherRight f x y h rewrite h = refl
north : ∀ f x → edge f D.north (D.left x) ≡ S.not (edge f D.north (D.right x))
north f x = refl
south : ∀ f x → edge f D.south (D.left x) ≡ S.not (edge f D.south (D.right x))
south f x = refl
