{-# OPTIONS --safe --cubical --guardedness #-}
module PGAIntegerStrictOrder where

open import Cubical.Foundations.Prelude
open import Cubical.Data.Bool using (Bool; true; false)
import Cubical.Data.Empty as E
import Cubical.Data.Int as Z
import Cubical.Data.Int.Order as O
import Agda.Builtin.Int as I
import Agda.Builtin.Nat as N
import PGABoundaryReadback as B
import PGAMarkedReflection as M
open import PGAIntegerFrameJoin using (to; mul)
open import PGAFrameScalePositive using (pos-suc)

data Verdict (P : Type) : Bool → Type where
  yes : P → Verdict P true
  no : (P → E.⊥) → Verdict P false
map : ∀ {P Q b} → (P → Q) → (Q → P) → Verdict P b → Verdict Q b
map f g (yes p) = yes (f p)
map f g (no n) = no (λ q → n (g q))

natural : ∀ i j → Verdict (Z.pos i O.< Z.pos j) (i N.< j)
natural N.zero N.zero = no (O.isIrrefl< {m = Z.pos 0})
natural N.zero (N.suc j) = yes (pos-suc j)
natural (N.suc i) N.zero = no (O.¬-pos<-zero {k = N.suc i})
natural (N.suc i) (N.suc j) = map (O.suc-≤-suc {m = Z.pos (N.suc i)} {n = Z.pos j}) (O.pred-≤-pred {m = Z.pos (N.suc i)} {n = Z.pos j}) (natural i j)

strict : ∀ i j → Verdict (to i O.< to j) (B.lt i j)
strict (I.pos i) (I.pos j) = natural i j
strict (I.negsuc i) (I.negsuc j) = map (O.-Dist< {m = Z.pos (N.suc j)} {n = Z.pos (N.suc i)}) (O.-Dist< {m = Z.negsuc i} {n = Z.negsuc j}) (natural (N.suc j) (N.suc i))
strict (I.negsuc i) (I.pos j) = yes O.negsuc<pos
strict (I.pos i) (I.negsuc j) = no (O.¬pos≤negsuc {k = N.suc i} {l = j})

agree : ∀ {P Q b c} → (P → Q) → (Q → P) → Verdict P b → Verdict Q c → b ≡ c
agree f g (yes p) (yes q) = refl
agree f g (yes p) (no n) = E.rec (n (f p))
agree f g (no n) (yes q) = E.rec (n (g q))
agree f g (no n) (no k) = refl

-- A positive common factor does not change the chart's strict-order bit.
scale-lt : ∀ x y s → Z.pos 0 O.< to s → B.lt x y ≡ B.lt (x M.* s) (y M.* s)
scale-lt x y s positive = agree forward reverse (strict x y) (strict (x M.* s) (y M.* s)) where
  path = cong₂ O._<_ (mul x s) (mul y s)
  forward : to x O.< to y → to (x M.* s) O.< to (y M.* s)
  forward h = transport (sym path) (O.0<o→<-·o {o = to s} {m = to x} {n = to y} positive h)
  reverse : to (x M.* s) O.< to (y M.* s) → to x O.< to y
  reverse h = O.0<o→<-·o-cancel {o = to s} {m = to x} {n = to y} positive (transport path h)
