{-# OPTIONS --cubical --safe #-}
module ConeBirthHistory where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import ConePairOrientation as C
import PairForwardSeed as P

-- Each extension retains all previous vertices and introduces ONE fresh
-- vertex. No coordinates, ordering on points, or orientation bit input.
data Add (X : Set) : Set where old : X → Add X; fresh : Add X
data Zero : Set where
One = Add Zero
Two = Add One
Three = Add Two
Four = Add Three
Five = Add Four

-- Policy: grow the base edge first, then its opposite-side split,
-- the hub, and the remaining arm. Birth order is construction data.
slot : Five → P.Pos
slot (old (old (old (old (old ())))))
slot (old (old (old (old fresh)))) = P.p0
slot (old (old (old fresh))) = P.p1
slot (old (old fresh)) = P.p2
slot (old fresh) = P.p3
slot fresh = P.p4
at : P.Pos → Five
at P.p0 = old (old (old (old fresh)))
at P.p1 = old (old (old fresh))
at P.p2 = old (old fresh)
at P.p3 = old fresh
at P.p4 = fresh
round : (i : P.Pos) → slot (at i) ≡ i
round P.p0 = refl
round P.p1 = refl
round P.p2 = refl
round P.p3 = refl
round P.p4 = refl
back : (v : Five) → at (slot v) ≡ v
back (old (old (old (old (old ())))))
back (old (old (old (old fresh)))) = refl
back (old (old (old fresh))) = refl
back (old (old fresh)) = refl
back (old fresh) = refl
back fresh = refl

-- The image of the fresh vertex of Two, not a choice at Five.
retainBase : Two → Five
retainBase x = old (old (old x))
tag : Five
tag = retainBase fresh
tagRole : slot tag ≡ P.p1
tagRole = refl
sign : Five → Five → Bool
sign x y = P.edge (P.at (slot x)) (P.at (slot y))
legal : P.all (λ i → P.all λ j → P.all λ k → P.tripleOK (slot (at i)) (slot (at j)) (slot (at k))) ≡ true
legal = refl

-- Read the bit only if someone asks for it in an external presentation.
bit : Five → Bool
bit first = C.not (P.eq (slot first) (slot tag))
agrees : P.all (λ i → P.all λ j → P.iff (sign (at i) (at j)) (C.sign (bit (at P.p1)) i j)) ≡ true
agrees = refl
relists : P.all (λ i → P.all λ j → P.iff (sign (at i) (at j)) (C.sign (bit (at P.p2)) (C.swap i) (C.swap j))) ≡ true
relists = refl
