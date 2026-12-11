{-# OPTIONS --safe --cubical #-}
module PGATransverseTransport where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import Agda.Builtin.Nat using (Nat)
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGARootProjection as R
import PGABoundaryReadback as B
import PGAMarkPerspectives as V
import PGAReverseMarkTest as T
import ReflectedPGACarrier as C

-- A mark-parallel line through the reflected root pulls back to the line
-- through the root parallel to the REFLECTED mark. Test that incidence
-- on the seed side of a single hinge. No output relation enters this bit.
module Angle {X L : Set} (eq : X → X → Bool) (join : X → X → L)
  (mir : L → X → X) (par : X → X → X → X → Bool) (p q : X) (rest : List X) where
  module G = I.Grow eq join mir (λ _ _ _ _ → false)
  poly = p ∷ q ∷ rest
  opening : L → X → Bool
  opening l x with G.has poly (mir l x) | eq p (mir l p) | par p q p (mir l p)
  ... | true | false | false = par (mir l p) (mir l q) p (mir l x)
  ... | _ | _ | _ = false
  any : List L → X → Bool
  any [] _ = false
  any (l ∷ ls) x = C.or (opening l x) (any ls x)
  ray : X → Bool
  ray x with G.has poly x
  ... | true = false
  ... | false = any (G.lines q (G.close rest p)) x
  bit : X → X → Bool
  bit x y = C.or (C.and (eq x p) (ray y)) (C.and (eq y p) (ray x))

module A = Angle M.same M.join M.mirror B.parallel M.p M.q M.rest
module D = Angle M.same M.join M.mirror B.parallel M.q M.p V.rest
act : Bool → I.Evidence → I.Evidence
act true (I.ev a b) = I.ev b a
act false e = e
-- Undo in the same view order, since each switch is its own inverse.
undo : ∀ a b e → act a (act b (act b (act a e))) ≡ e
undo false false e = refl
undo true false (I.ev _ _) = refl
undo false true (I.ev _ _) = refl
undo true true (I.ev _ _) = refl

transported : I.G.Rel
transported x y = T.fold (λ u → T.fold (λ v → act (A.bit x y) (act (D.bit u v) (V.Back.relation u v))) (T.S.images y)) (T.S.images x)
count : V.Class → Nat
count c = I.Audit.tally (λ x y → V.hit c (V.classify (R.Peak.relation x y) (transported x y))) M.expected
compatible : V.counts (count V.agree) (count V.opposite) (count V.firstOnly) (count V.secondOnly) (count V.absent) (count V.conflict) ≡ V.counts 57 0 4 2 73 0
compatible = refl

-- Overlap compatibility is not a license to include the two unilateral
-- results. In particular the mark-length premise of one does NOT descend.
x = M.a
y = M.point 1 3
length-lost : I.sameLength M.p M.q x y ≡ false
length-lost = refl
reverse-only : transported x y ≡ I.yes
reverse-only = refl
