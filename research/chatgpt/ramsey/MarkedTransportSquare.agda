{-# OPTIONS --cubical --safe #-}
module MarkedTransportSquare where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; suc; _==_)
open import Agda.Builtin.List using (List; []; _∷_)
open import Agda.Builtin.Cubical.Path using (_≡_)
open import MarkedChain using (Rows; diagonal; same; _and_)
open import MarkedEntryRow using (edge; filter; not; any)
open import MarkedFirstSquare using (S; A; V; legal; all; count)

-- Walk corner, spoke, inner, outer at each of the four corners.
ring : Rows
ring = 0 ∷ 1 ∷ 8 ∷ 9 ∷ 3 ∷ 7 ∷ 10 ∷ 11 ∷ 2 ∷ 4 ∷ 12 ∷ 13 ∷ 6 ∷ 5 ∷ 14 ∷ 15 ∷ []
step : Rows → Nat → Nat
step [] x = x  -- the pole is fixed
step (i ∷ rest) x with i == x
... | false = step rest x
... | true = head rest where
  head : Rows → Nat
  head [] = 0
  head (j ∷ _) = j
T = step ring
inSet : Nat → Rows → Bool
inSet x = any (x ==_)
image : Rows → Rows
image xs = filter (λ x → any (λ i → T i == x) xs) V
T-permutation : all (λ y → count (filter (λ x → T x == y) V) == 1) V ≡ true
T-permutation _ = true
flip : Nat → Nat → Bool
flip x y with x == y
... | true = true
... | false = not (same (edge diagonal x y) (edge diagonal (T x) (T y)))
allSigns : all (λ x → all (flip x) V) V ≡ true
allSigns _ = true

-- Each growth map in each chart is inclusion with unchanged ambient sign.
-- image uses ambient descending order, as required by legal.
otherCorners : (legal 3 3 (image S) and legal 4 3 (image A)) ≡ true
otherCorners _ = true
subset : Rows → Rows → Bool
subset xs ys = all (λ x → inSet x ys) xs
fourEdges : (subset S A and (subset A V and (subset (image S) (image A) and subset (image A) V))) ≡ true
fourEdges _ = true

-- Commutation for every vertex of the flag: restriction of the ambient
-- turn agrees with both diagonal comparisons, including layer membership.
flag : all (λ x → same (inSet x S) (inSet (T x) (image S)) and
                  same (inSet x A) (inSet (T x) (image A))) V ≡ true
flag _ = true

-- Preserve the directed corner/spoke pairing, not just the two sets.
record Frame : Set where
  constructor frame
  field c0 c1 c2 c3 u0 u1 u2 u3 : Nat
initial = frame 0 3 2 6 1 7 4 5
push : Frame → Frame
push (frame a b c d u v w z) = frame (T a) (T b) (T c) (T d) (T u) (T v) (T w) (T z)
seed : Frame → Rows
seed (frame a b c d u v w z) = a ∷ b ∷ c ∷ u ∷ w ∷ []
mark-square : all (λ x → same (inSet x (seed (push initial))) (inSet x (image S))) V ≡ true
mark-square _ = true
moved : inSet 0 (image S) ≡ false
moved _ = false
