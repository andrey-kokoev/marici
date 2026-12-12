{-# OPTIONS --safe --cubical #-}
module PGALocalGapRefinement where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAMonotoneGridJourney as Path

module Law (π : Plane) (p q : Plane.Point π) where
  open Plane π
  module W = Walk π
  open W.State
  vertex : Bool → Point → Point → Point
  vertex h l r = turn h (midpoint l r) l
  insert : Bool → Point → List Point → List Point
  insert h l [] = vertex h l q ∷ []
  insert h l (r ∷ rs) = vertex h l r ∷ r ∷ insert h r rs
  retain : List Point → List Point
  retain (_ ∷ r ∷ rs) = r ∷ retain rs
  retain _ = []
  readback : ∀ h l xs → retain (insert h l xs) ≡ xs
  readback h l [] = refl
  readback h l (r ∷ rs) rewrite readback h r rs = refl

  color : List Point → W.Rel
  color xs u v with W.G.has xs u
  ... | false = I.missing
  ... | true with W.G.has xs v | same u v
  ...   | true | false with congruent p q u v
  ...     | true = I.yes
  ...     | false = I.no
  color xs u v | true | _ | _ = I.missing
  put : W.Mark → List Point → W.State
  put m xs = W.state m xs (color xs)
  push : Bool → W.State → W.State
  push h s = put (mark s) (insert h p (sites s))
  pull : W.State → W.State
  pull s = put (mark s) (retain (sites s))
  Canon : W.State → Set
  Canon s = put (mark s) (sites s) ≡ s
  exact : ∀ h s → Canon s → pull (push h s) ≡ s
  exact h s ok rewrite readback h p (sites s) = ok

module L = Law Ref.chart M.p M.q
module G = Path.Grid Ref.chart
moves : G.Moves
G.Moves.Valid moves _ _ = L.Canon
G.Moves.seed moves = refl
G.Moves.E moves _ _ = L.push true
G.Moves.N moves _ _ = L.push false
G.Moves.undoE moves _ _ = L.pull
G.Moves.undoN moves _ _ = L.pull
G.Moves.stepE moves _ = refl
G.Moves.stepN moves _ = refl
G.Moves.cutE moves = L.exact true _
G.Moves.cutN moves = L.exact false _
module Run = G.Run moves
open Run public using (up; down; tour; once; twice)
