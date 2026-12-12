{-# OPTIONS --safe --cubical #-}
module PGALocalAntipode where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_; _-_; _<_; _==_)
open import PGAAbstractJourney using (Plane; module Walk)
import PGALocalCycleFold as C
import PGAInheritedRelation as I

module Lift (π : Plane) where
  open Plane π
  module W = Walk π
  module D = C.Fold π
  halfTurn : Point → Point → Point
  halfTurn o x = turn true o (turn true o x)
  far : Point → Point → List Point → Point
  far o b [] = b
  far o b (x ∷ xs) with closer o b x
  ... | true = far o x xs
  ... | false = far o b xs
  pole : Point → List Point → Point
  pole o xs = halfTurn (far o o xs) o
  reflected : Point → List Point → List Point
  reflected o [] = []
  reflected o (x ∷ xs) = halfTurn o x ∷ reflected o xs
  fresh : Point → List Point → List Point
  fresh o ring = h ∷ reflected h ring where h = pole o ring

  -- A site write has the form old ++ pole :: images, with one image
  -- for each old site. Cutting the first half restores the actual list,
  -- not just a pointwise-equal reconstruction of its coordinates.
  take : Nat → List Point → List Point
  take (suc n) (x ∷ xs) = x ∷ take n xs
  take _ _ = []
  cut : List Point → List Point
  cut xs = take (D.half (W.length xs)) xs
  len++ : ∀ xs ys → W.length (xs D.++ ys) ≡ W.length xs + W.length ys
  len++ [] ys = refl
  len++ (x ∷ xs) ys rewrite len++ xs ys = refl
  plusS : ∀ n m → n + suc m ≡ suc (n + m)
  plusS zero m = refl
  plusS (suc n) m rewrite plusS n m = refl
  halfOdd : ∀ n → D.half (n + suc n) ≡ n
  halfOdd zero = refl
  halfOdd (suc n) rewrite plusS n (suc n) | halfOdd n = refl
  take++ : ∀ xs ys → take (W.length xs) (xs D.++ ys) ≡ xs
  take++ [] ys = refl
  take++ (x ∷ xs) ys rewrite take++ xs ys = refl
  cut++ : ∀ xs ys → W.length ys ≡ suc (W.length xs) → cut (xs D.++ ys) ≡ xs
  cut++ xs ys sz rewrite len++ xs ys | sz | halfOdd (W.length xs) = take++ xs ys

  -- Treat the first oriented rim step as one unit. Doubling an old
  -- radius gives its successor, so their difference is the old radius.
  -- After half a circuit the radius is its negative. This determines
  -- the period. Each fresh radius is the sum of two neighboring radii.
  pow : Nat → Nat
  pow zero = 1
  pow (suc k) = pow k + pow k
  red : Nat → Nat → Nat
  red m x with x < m
  ... | true = x
  ... | false = x - m
  radii : Nat → Nat → Nat → List Nat
  radii zero m x = []
  radii (suc k) m x = x ∷ radii k m (red m (x + x))
  append : List Nat → List Nat → List Nat
  append [] ys = ys
  append (x ∷ xs) ys = x ∷ append xs ys
  sums : Nat → Nat → List Nat → List Nat
  sums m x [] = []
  sums m x (y ∷ ys) = red m (x + y) ∷ sums m y ys
  lookup : List Point → List Nat → Point → Maybe Nat
  lookup (x ∷ xs) (k ∷ ks) u with same x u
  ... | true = just k
  ... | false = lookup xs ks u
  lookup _ _ _ = nothing
  -- Propagate an observed old chord by translation or reversal. No
  -- color is supplied by its address. An unobserved gap stays blank.
  gap : Nat → Nat → Nat
  gap x y = (x - y) + (y - x)
  row : Nat → Nat → Point → Nat → List Point → List Nat → W.Rel → Maybe I.Evidence
  row m d x k (y ∷ ys) (l ∷ ls) e with gap k l == d
  ... | true = just (e x y)
  ... | false with gap k l == (m - d)
  ...   | true = just (e x y)
  ...   | false = row m d x k ys ls e
  row _ _ _ _ _ _ _ = nothing
  observe : Nat → Nat → List Point → List Nat → W.Rel → I.Evidence
  observe m d (x ∷ xs) (k ∷ ks) e with row m d x k xs ks e
  ... | just c = c
  ... | nothing = observe m d xs ks e
  observe _ _ _ _ _ = I.missing
  sign : Nat → List Point → List Nat → W.Rel → Maybe Nat → Maybe Nat → I.Evidence
  sign m ring ks e (just x) (just y) with x == y
  ... | true = I.missing
  ... | false = observe m (gap x y) ring ks e
  sign _ _ _ _ _ _ = I.missing
  relation : Point → List Point → List Point → W.Rel → W.Rel
  relation o old ring e u v with W.G.has old u | W.G.has old v
  ... | true | true = e u v
  ... | _ | _ = sign m ring ks e (value u) (value v) where
    n = W.length ring
    m = suc (pow (D.half n))
    ks = radii n m 1
    tails : List Nat → List Nat
    tails [] = []
    tails (x ∷ xs) = sums m x (append xs (x ∷ []))
    value = lookup (ring D.++ fresh o ring) (append ks (0 ∷ tails ks))
