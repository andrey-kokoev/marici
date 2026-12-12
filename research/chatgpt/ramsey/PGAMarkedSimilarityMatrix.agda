{-# OPTIONS --safe --cubical --guardedness #-}
module PGAMarkedSimilarityMatrix where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
open import Agda.Builtin.Bool
open import PGAIntegerFrameJoin using (point; line; move; joins; section)
import HomogeneousFrameChange as H
import PGAMarkedReflection as M

-- Clear denominators before constructing the matrix. The identities need
-- no division or cancellation and even hold over a commutative ring.
module Algebra (R : CommRing ℓ-zero) (u v : H.Coordinates.V R) where
  module V = H.Coordinates R
  open CommRingStr (snd R)
  open V.V u renaming (x to x₀; y to y₀; z to w₀)
  open V.V v renaming (x to x₁; y to y₁; z to w₁)
  two = 1r + 1r
  a = x₁ · w₀ - x₀ · w₁
  b = y₁ · w₀ - y₀ · w₁
  k = two · w₀ · w₁
  t = V.v (two · x₀ · w₁) (two · y₀ · w₁) k
  matrix : Bool → V.M
  matrix true = V.cols (V.v a b 0r) (V.v (- b) a 0r) t
  matrix false = V.cols (V.v a b 0r) (V.v b (- a) 0r) t
  first : ∀ h → V.act (matrix h) (V.v 0r 0r 1r) ≡ V.scale (two · w₁) u
  first true = V.xyz (solve! R) (solve! R) (solve! R)
  first false = V.xyz (solve! R) (solve! R) (solve! R)
  second : ∀ h → V.act (matrix h) (V.v two 0r 1r) ≡ V.scale (two · w₀) v
  second true = V.xyz (solve! R) (solve! R) (solve! R)
  second false = V.xyz (solve! R) (solve! R) (solve! R)
  factor = a · a + b · b
  direction : Bool → fst R → fst R → V.V
  direction h x y = V.act (matrix h) (V.v x y 0r)
  products : ∀ h x y X Y → V.dot (direction h x y) (direction h X Y) ≡ factor · (x · X + y · Y)
  products true x y X Y = solve! R
  products false x y X Y = solve! R

module Build (u v : M.Point) where
  open Algebra ℤCommRing (point u) (point v) public
  apply : Bool → M.Point → M.Point
  apply h = move (matrix h)
  join-law : ∀ h p q → line (M.join (apply h p) (apply h q)) ≡ V.act (V.co (matrix h)) (line (M.join p q))
  join-law h = joins (matrix h)
  origin : ∀ h → point (apply h M.p) ≡ V.scale (CommRingStr._·_ (snd ℤCommRing) two (V.V.z (point v))) (point u)
  origin h = section (V.act (matrix h) (point M.p)) ∙ first h
  tip : ∀ h → point (apply h M.q) ≡ V.scale (CommRingStr._·_ (snd ℤCommRing) two (V.V.z (point u))) (point v)
  tip h = section (V.act (matrix h) (point M.q)) ∙ second h
