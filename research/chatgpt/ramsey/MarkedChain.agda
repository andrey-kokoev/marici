{-# OPTIONS --cubical --safe #-}
module MarkedChain where

open import Agda.Builtin.Cubical.Path using (_≡_)
open import Agda.Builtin.Nat using (Nat; zero; suc; div-helper; mod-helper; _==_)
open import Agda.Builtin.List using (List; []; _∷_)
open import Agda.Builtin.Bool using (Bool; true; false)

-- Concrete witnesses, not a constructor. Row i encodes edges to j < i
-- by bit j. Appending rows therefore preserves the labelled induced prefix.
Rows = List Nat

_++_ : Rows → Rows → Rows
[] ++ ys = ys
(x ∷ xs) ++ ys = x ∷ (xs ++ ys)

five eight diagonal spoke via44 via35 : Rows
five = 0 ∷ 1 ∷ 0 ∷ 5 ∷ 6 ∷ []
eight = five ++ (0 ∷ 37 ∷ 40 ∷ [])
diagonal = eight ++ (185 ∷ 373 ∷ 318 ∷ 1131 ∷ 1254 ∷ 4751 ∷ 4563 ∷ 18652 ∷ 43698 ∷ [])
spoke = eight ++ (49 ∷ 42 ∷ 134 ∷ 208 ∷ 3840 ∷ [])
via44 = diagonal ++ (64768 ∷ 30 ∷ 279721 ∷ 987783 ∷ 943632 ∷ 991589 ∷ 3541832 ∷ [])
via35 = spoke ++ (1119 ∷ 16376 ∷ 15633 ∷ 45674 ∷ 101545 ∷ 5647 ∷ 395877 ∷ 34796 ∷ 858554 ∷ 204103 ∷ 5245846 ∷ [])

bit : Nat → Nat → Bool
bit n zero = mod-helper 0 1 n 1 == 1
bit n (suc j) = bit (div-helper 0 1 n 1) j

row : Rows → Nat → Nat
row [] _ = 0
row (x ∷ _) zero = x
row (_ ∷ xs) (suc j) = row xs j

length : Rows → Nat
length [] = 0
length (_ ∷ xs) = suc (length xs)

desc : Nat → Rows
desc zero = []
desc (suc n) = n ∷ desc n

same : Bool → Bool → Bool
same true b = b
same false false = true
same false true = false

neighbors : Bool → Nat → Rows → Rows
neighbors s r [] = []
neighbors s r (v ∷ vs) with same s (bit r v)
... | true = v ∷ neighbors s r vs
... | false = neighbors s r vs

_and_ : Bool → Bool → Bool
true and b = b
false and _ = false

-- No k-clique of sign s among these descending distinct labels:
-- partition subsets according to whether they include the largest label.
free : Rows → Bool → Nat → Rows → Bool
free g s zero vs = false
free g s (suc k) [] = true
free g s (suc k) (v ∷ vs) = free g s k (neighbors s (row g v) vs) and free g s (suc k) vs

stage : Nat → Nat → Nat → Rows → Bool
stage n a b g = (length g == n) and (free g true a (desc n) and free g false b (desc n))

both-chains : (stage 5 3 3 five and (stage 8 3 4 eight and
              (stage 17 4 4 diagonal and (stage 24 4 5 via44 and
              (stage 13 3 5 spoke and stage 24 4 5 via35))))) ≡ true
both-chains i = true
