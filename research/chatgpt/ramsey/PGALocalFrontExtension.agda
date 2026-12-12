{-# OPTIONS --safe --cubical #-}
module PGALocalFrontExtension where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I

module Law (π : Plane) (origin tip : Plane.Point π) where
  open Plane π
  module W = Walk π
  open W.State
  data Axis : Set where E N : Axis
  end : Axis → Point
  end E = tip
  end N = turn true origin tip
  halfTurn : Point → Point → Point
  halfTurn o x = turn true o (turn true o x)
  shift : Axis → Point → Point
  shift a x = halfTurn (midpoint origin (end a)) (halfTurn origin x)

  _++_ : List Point → List Point → List Point
  [] ++ ys = ys
  (x ∷ xs) ++ ys = x ∷ (xs ++ ys)
  emit keep : Axis → List Point → List Point → List Point
  emit a live [] = []
  emit a live (x ∷ xs) with W.G.has live (shift a x)
  ... | true = emit a live xs
  ... | false = shift a x ∷ emit a live xs
  keep a live [] = []
  keep a live (x ∷ xs) with W.G.has live (shift a x)
  ... | true = x ∷ keep a live xs
  ... | false = keep a live xs
  color : List Point → W.Rel
  color xs u v with W.G.has xs u
  ... | false = I.missing
  ... | true with W.G.has xs v | same u v
  ...   | true | false with parallel origin tip u v | parallel origin (end N) u v
  ...     | false | false = I.no
  ...     | _ | _ = I.yes
  color xs u v | true | _ | _ = I.missing
  put : W.Mark → List Point → W.State
  put m xs = W.state m xs (color xs)
  push pull : Axis → W.State → W.State
  push a (W.state m xs _) = put m (xs ++ emit a live live) where live = origin ∷ xs
  pull a (W.state m xs _) = put m (keep a (origin ∷ xs) xs)
