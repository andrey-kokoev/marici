{-# OPTIONS --cubical --safe #-}
module ReversibleSlotBirth where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List

-- A birth graph contains precisely its occupied slots. Slot order gives
-- the directed mark; there is one active edge iff both slots are full.
-- Names are not history. A caller can supply any unused name for birth.
data Empty : Set where
Not : Set → Set
Not A = A → Empty

data Slots (A : Set) : Set where
  vacant : Slots A
  root : A → Slots A
  marked : (a b : A) → Not (a ≡ b) → Slots A

data Move {A : Set} : Slots A → Slots A → Set where
  first : ∀ a → Move vacant (root a)
  second : ∀ a b (fresh : Not (a ≡ b)) → Move (root a) (marked a b fresh)

data Result (A : Set) : Set where
  stop : Result A
  to : Slots A → Result A
back : ∀ {A} → Slots A → Result A
back vacant = stop
back (root _) = to vacant
back (marked a _ _) = to (root a)
undo : ∀ {A} {s t : Slots A} → Move s t → back t ≡ to s
undo (first _) = refl
undo (second _ _ _) = refl
redo : ∀ {A} (t s : Slots A) → back t ≡ to s → Move s t
redo vacant _ ()
redo (root a) _ refl = first a
redo (marked a b p) _ refl = second a b p

-- In this small graph class each occupied position names exactly one
-- site. Matching positions is a bijection and preserves the sole edge.
data Iso {A B : Set} : Slots A → Slots B → Set where
  zero : Iso vacant vacant
  one : ∀ {a b} → Iso (root a) (root b)
  two : ∀ {a b x y p q} → Iso (marked a b p) (marked x y q)

forwardUnique : ∀ {A B} {s t : Slots A} {u v : Slots B} → Iso s u → Move s t → Move u v → Iso t v
forwardUnique zero (first _) (first _) = one
forwardUnique one (second _ _ _) (second _ _ _) = two
backwardUnique : ∀ {A B} {s t : Slots A} {u v : Slots B} → Iso t v → Move s t → Move u v → Iso s u
backwardUnique one (first _) (first _) = zero
backwardUnique two (second _ _ _) (second _ _ _) = one

-- Executable birth returns both the new slots and evidence that this
-- was a slot move. The graph adapter supplies fresh names, not a stage.
record Filled {A : Set} (s : Slots A) : Set where
  constructor fill
  field out : Slots A
        move : Move s out
firstFill : ∀ {A} (x : A) → Filled vacant
firstFill x = fill (root x) (first x)
secondFill : ∀ {A} (x y : A) → Not (x ≡ y) → Filled (root x)
secondFill x y d = fill (marked x y d) (second x y d)
fillUndo : ∀ {A} {s : Slots A} (f : Filled s) → back (Filled.out f) ≡ to s
fillUndo f = undo (Filled.move f)
