{-# OPTIONS --safe --cubical #-}
module PGATransportNegativeControl where

-- Independent countermodel only. No move or transport imports this module.
import Agda.Builtin.Int
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; _+_; _-_)
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGARootProjection as R
import PGAFourClosure as F
import PGATransverseTransport as T

-- Fitted labels in M.expected order. Use them solely to falsify a proposed
-- implication, never to extend the constructed relation.
labels : List Nat
labels = 3 ∷ 16 ∷ 1 ∷ 2 ∷ 4 ∷ 9 ∷ 5 ∷ 13 ∷ 15 ∷ 11 ∷ 7 ∷ 6 ∷ 12 ∷ 10 ∷ 14 ∷ 0 ∷ 8 ∷ []
lookup : M.Point → List M.Point → List Nat → Nat
lookup p (x ∷ xs) (k ∷ ks) with M.same p x
... | true = k
... | false = lookup p xs ks
lookup _ _ _ = 17
residue : Nat → I.Evidence
residue 1 = I.yes
residue 2 = I.yes
residue 4 = I.yes
residue 8 = I.yes
residue 9 = I.yes
residue 13 = I.yes
residue 15 = I.yes
residue 16 = I.yes
residue _ = I.no
ix : M.Point → Nat
ix p = lookup p M.expected labels
ref : I.G.Rel
ref x y with M.same x y
... | true = I.missing
... | false = residue ((ix x - ix y) + (ix y - ix x))
extends : I.agrees M.expected ref (λ x y → I.merge (ref x y) (R.Peak.relation x y)) ≡ true
extends = refl
total : I.Audit.tally (λ x y → I.Audit.val {M.Point} (ref x y)) M.expected ≡ 136
total = refl
valid : F.Audit.exceptions ref M.expected ≡ 0
valid = refl

-- BOTH unilateral predictions disagree with one valid extension.
first : ref T.x T.y ≡ I.no
first = refl
secondX = M.pt (Agda.Builtin.Int.negsuc 0) (Agda.Builtin.Int.pos 2) (Agda.Builtin.Int.pos 1)
second : ref secondX T.y ≡ I.yes
second = refl
prediction : T.transported secondX T.y ≡ I.no
prediction = refl
