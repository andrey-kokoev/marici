{-# OPTIONS --cubical --safe #-}
module SpokeRowDecoder where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; _+_; _==_)
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import PentagonForwardMark using (Direction; north; east; south; west)
import ConeHistoryEight as H
open import SewnCornerSpoke
open import SeamAnchorRows using (both)
open import SeamRotationFreedom using (same; all; phases)

record Face : Set where
  constructor face
  field n e s w : Bool
get : Face → Direction → Bool
get (face n e s w) north = n
get (face n e s w) east = e
get (face n e s w) south = s
get (face n e s w) west = w
bit : Bool → Nat
bit true = 1
bit false = 0
weight : Face → Nat
weight (face n e s w) = bit n + bit e + bit s + bit w

-- C and S are red contacts from the marked first spoke to the second copy.
-- Three common blues are already in the first copy. Three red links
-- (pole, own corner, opposite spoke) are already outside the second copy.
budget : Face → Face → Bool
budget c s = both ((3 + (bit (not (Face.n c)) + bit (not (Face.e c)) + bit (not (Face.s c)) + bit (not (Face.w c)))) == 4)
                  ((3 + weight c + weight s) == 8)
row : Face → Face → H.Vertex → Bool
row c s (H.c d) = get c d
row c s (H.s d) = get s d
edge : Face → Face → Site → Site → Bool
edge c s (first _) (second y) = row c s y
edge c s (second y) (first _) = row c s y
edge c s x y = red x y
patch = pole ∷ first (H.s north) ∷ prepend second H.vertices []
clear : Face → Face → Bool
clear c s = not (Check.tetra (edge c s) true patch ∨ Check.tetra (edge c s) false patch)

-- Read the direction and handedness from the row itself; no frame list.
mark : Face → Direction
mark (face false _ _ _) = north
mark (face true false _ _) = east
mark (face true true false _) = south
mark _ = west
prev : Direction → Direction
prev i = H.next (H.next (H.next i))
other : Face → Face → Direction
other c s with get s (H.next (mark c))
... | false = H.next (mark c)
... | true = prev (mark c)
fits : Face → Face → Bool
fits c s = all (λ i → both (same (not (get c i)) (H.eq (mark c) i))
                       (same (not (get s i)) (H.eq (mark c) i ∨ H.eq (other c s) i))) phases

-- Finite reflection over a single row, not over seam completions.
B : (Bool → Bool) → Bool
B p = both (p false) (p true)
elimB : ∀ p → B p ≡ true → ∀ b → p b ≡ true
elimB p h false = left′ (p false) (p true) h where
  left′ : ∀ a b → both a b ≡ true → a ≡ true
  left′ true b h = refl
elimB p h true = right′ (p false) (p true) h where
  right′ : ∀ a b → both a b ≡ true → b ≡ true
  right′ true b h = h
F : (Face → Bool) → Bool
F p = B λ n → B λ e → B λ s → B λ w → p (face n e s w)
elimF : ∀ p → F p ≡ true → ∀ x → p x ≡ true
elimF p h (face n e s w) = elimB (r n e s) (elimB (q n e) (elimB (t n) (elimB u h n) e) s) w where
  r : Bool → Bool → Bool → Bool → Bool
  r = λ i j k l → p (face i j k l)
  q : Bool → Bool → Bool → Bool
  q = λ i j k → B (r i j k)
  t : Bool → Bool → Bool
  t = λ i j → B (q i j)
  u : Bool → Bool
  u = λ i → B (t i)
rule : Face → Face → Bool
rule c s = not (both (budget c s) (clear c s)) ∨ fits c s
checked : F (λ c → F (rule c)) ≡ true
checked = refl

decode : ∀ c s → budget c s ≡ true → clear c s ≡ true → fits c s ≡ true
decode c s a b = apply (elimF (rule c) (elimF (λ x → F (rule x)) checked c) s) where
  apply : rule c s ≡ true → fits c s ≡ true
  apply h rewrite a | b = h
