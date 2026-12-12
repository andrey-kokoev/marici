{-# OPTIONS --cubical --safe #-}
module Contact where

open import AbstractConeExtension public
open import AbstractDiagonalBoundary public using (Color; opp; same)
  renaming (red to Y; blue to N)
open import Agda.Builtin.Equality public using (_≡_; refl)

-- Shape counts sites in unary. A row assigns one color to each old site.
-- This triangular table has no diagonal and no second copy of a pair.
Site : Shape → Set
Site end = Void
Site (step n) = Add (Site n)

Row : Shape → Set
Row n = Site n → Color

data Graph : Shape → Set where
  empty : Graph end
  add : ∀ {n} → Graph n → Row n → Graph (step n)

Edge : ∀ {n} → Graph n → Color → Site n → Site n → Set
Edge empty c ()
Edge (add g x) c = Insert.Edge (Edge g c) (λ i → same c (x i))

loopless : ∀ {n} (g : Graph n) c i → Not (Edge g c i i)
loopless empty c ()
loopless (add g x) c apex e = e
loopless (add g x) c (old i) = loopless g c i

symmetric : ∀ {n} (g : Graph n) c i j → Edge g c i j → Edge g c j i
symmetric empty c ()
symmetric (add g x) c apex apex e = e
symmetric (add g x) c apex (old j) e = e
symmetric (add g x) c (old i) apex e = e
symmetric (add g x) c (old i) (old j) = symmetric g c i j

-- The source includes the proposed row. The target designates the last
-- position by construction. Marks on the old positions travel unchanged.
record Source (n : Shape) (Marks : Set) : Set where
  constructor source
  field parent : Graph n
        row : Row n
        marks : Marks
record Target (n : Shape) (Marks : Set) : Set where
  constructor target
  field child : Graph (step n)
        marks : Marks

forward : ∀ {n M} → Source n M → Target n M
forward (source g x m) = target (add g x) m
-- Split at any order before specializing to a nonempty graph. This avoids
-- indexed matches that do not compute on Cubical Agda transports.
Parts : Shape → Set → Set
Parts end M = M
Parts (step n) M = Source n M
splitLast : ∀ {n M} → Graph n → M → Parts n M
splitLast empty m = m
splitLast (add g x) m = source g x m
reverse : ∀ {n M} → Target n M → Source n M
reverse (target g m) = splitLast g m

reverse-forward : ∀ {n M} (s : Source n M) → reverse (forward s) ≡ s
reverse-forward (source g x m) = refl
Rebuilt : ∀ {n} {M : Set} → Graph n → M → Set
Rebuilt {end} g m = Unit
Rebuilt {step n} g m = forward (reverse (target g m)) ≡ target g m
rebuild : ∀ {n M} (g : Graph n) (m : M) → Rebuilt g m
rebuild empty m = unit
rebuild (add g x) m = refl
forward-reverse : ∀ {n M} (t : Target n M) → forward (reverse t) ≡ t
forward-reverse (target g m) = rebuild g m
