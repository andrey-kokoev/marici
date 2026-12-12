{-# OPTIONS --safe --cubical #-}
module PGAExposedStripProbe where

open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat
open import Agda.Builtin.Bool
open import Agda.Builtin.List
import PGAMarkedReflection as M
import PGAExposedSideRule as X
import PGAFrameAscentCheck as Ref
import PGALocalStripCheck as B
module G = X.Growth Ref.chart
module Rule = G.Rule X.left true

-- Test the old support rule unchanged, on actual strip outputs. This is
-- a probe of geometry only: no assumed old-site order or output relation.
size : Maybe B.L.W.State → Nat
size nothing = 0
size (just (B.L.W.state B.L.W.bare _ _)) = 0
size (just (B.L.W.state (B.L.W.arc p q) xs _)) with Rule.grow p q xs
... | nothing = 0
... | just ys = B.L.W.length ys
v = B.L.up (B.vertical B.last) B.begin
h = B.L.up (B.swap (B.vertical B.last)) B.begin
vertical-size : size v ≡ 8
vertical-size = refl
horizontal-size : size h ≡ 8
horizontal-size = refl

subseq : List M.Point → List M.Point → Bool
subseq [] ys = true
subseq (x ∷ xs) [] = false
subseq old@(x ∷ xs) (y ∷ ys) with M.same x y
... | true = subseq xs ys
... | false = subseq old ys
keeps : Maybe B.L.W.State → Bool
keeps (just (B.L.W.state (B.L.W.arc p q) xs _)) with Rule.grow p q xs
... | just ys = subseq xs ys
... | nothing = false
keeps _ = false
ordered-v : keeps v ≡ true
ordered-v = refl
ordered-h : keeps h ≡ true
ordered-h = refl
