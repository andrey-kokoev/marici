{-# OPTIONS --cubical --safe #-}
module FreeSingletonBirth where

open import Agda.Builtin.Cubical.Path using (_≡_)
open import Agda.Builtin.Bool using (Bool)

-- Abstract vertex carriers before and after the rule. The constructor
-- is the entire positive input of the rule, not a point of a plane.
data Before : Set where
data After : Set where born : After
retain : Before → After
retain ()

-- Universal property: a map out of the new stage is specified by its
-- value on born. There are no old values to specify or preserve.
place : {X : Set} → X → After → X
place x born = x
value : {X : Set} → (After → X) → X
value f = f born
beta : {X : Set} (x : X) → value (place x) ≡ x
beta x i = x
eta : {X : Set} (f : After → X) → place (value f) ≡ f
eta f i born = f born

-- [2,2] forbids each possible sign on a distinct pair. Neither sign
-- is assigned at birth: there is no such pair. No loop convention.
Distinct : After → After → Set
Distinct x y = (x ≡ y) → Before
noPair : (x y : After) → Distinct x y → Before
noPair born born d = d (λ _ → born)
sign : (x y : After) → Distinct x y → Bool
sign x y d with noPair x y d
... | ()

-- A plane is used only at realization. For any supplied point, its
-- existing line incidences pull back along place. No line is chosen.
module Realize (Point Line : Set) (On : Line → Point → Set) where
  incidence : (p : Point) → Line → After → Set
  incidence p l v = On l (place p v)
  atBirth : (p : Point) (l : Line) → incidence p l born ≡ On l p
  atBirth p l i = On l p

  -- Changing the realization commutes with birth, even for arbitrary
  -- point maps. This equation does not assert they preserve incidence.
  natural : {Q : Set} (t : Point → Q) (p : Point) →
            (λ v → t (place p v)) ≡ place (t p)
  natural t p i born = t p
