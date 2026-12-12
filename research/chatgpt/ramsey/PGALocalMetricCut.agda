{-# OPTIONS --safe --cubical #-}
module PGALocalMetricCut where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Int using (Int)
import PGAMarkedReflection as M
import PGABoundaryReadback as D
import PGAFrameAscentCheck as Ref
import PGALocalUniformObservationReturn as Obs
open M using (Point; _*_)
module O = Obs.Return Ref.chart
module W = O.W

record Radius : Set where
  constructor frac
  field num den : Int
shorter : Radius → Radius → Bool
shorter (frac n d) (frac m f) = D.lt (n * f) (m * d)
far : Point → Point → List Point → Point
far x y [] = y
far x y (z ∷ zs) with D.closer x y z
... | true = far x z zs
... | false = far x y zs
radius : List Point → Point → Radius
radius xs x = frac (D.d2 x y) (D.sq (M.Point.w x * M.Point.w y)) where y = far x x xs

record Cut : Set where
  constructor cut
  field score : Radius; prefix : List Point
-- The prefix belongs to the selected occurrence, not to a synthetic point.
pick : List Point → List Point → Maybe Cut
pick all [] = nothing
pick all (x ∷ xs) with pick all xs
... | nothing = just (cut (radius all x) [])
... | just (cut best before) with shorter best (radius all x)
...   | true = just (cut best (x ∷ before))
...   | false = just (cut (radius all x) [])
sites : W.State → List Point
sites s with pick xs xs where xs = W.State.sites s
... | nothing = []
... | just c = Cut.prefix c
module Decode = O.Decode sites W.State.mark
