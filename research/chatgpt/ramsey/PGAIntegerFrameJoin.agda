{-# OPTIONS --safe --cubical --guardedness #-}
module PGAIntegerFrameJoin where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
import Cubical.Data.Int as Z
import Cubical.Data.Nat as N
import Agda.Builtin.Int as I
import PGAMarkedReflection as M
import ReflectedPGACarrier as C
import HomogeneousFrameChange as H
module V = H.Coordinates ℤCommRing

-- The chart and the solver use different integer types and operations.
to : I.Int → Z.ℤ
to (I.pos n) = Z.pos n
to (I.negsuc n) = Z.negsuc n
from : Z.ℤ → I.Int
from (Z.pos n) = I.pos n
from (Z.negsuc n) = I.negsuc n
back : ∀ x → to (from x) ≡ x
back (Z.pos n) = refl
back (Z.negsuc n) = refl
neg : ∀ x → to (C.neg x) ≡ Z.- to x
neg (I.pos N.zero) = refl
neg (I.pos (N.suc n)) = refl
neg (I.negsuc n) = refl
difference : ∀ m n → to (M.natDifference m n) ≡ m Z.ℕ- n
difference N.zero N.zero = refl
difference N.zero (N.suc n) = refl
difference (N.suc m) N.zero = refl
difference (N.suc m) (N.suc n) = difference m n
add : ∀ x y → to (x M.+ y) ≡ to x Z.+ to y
add (I.pos m) (I.pos n) = Z.pos+ m n
add (I.pos m) (I.negsuc n) = difference m (N.suc n) ∙ Z.pos- m (N.suc n)
add (I.negsuc m) (I.pos n) = add (I.pos n) (I.negsuc m) ∙ Z.+Comm (Z.pos n) (Z.negsuc m)
add (I.negsuc m) (I.negsuc n) = cong Z.negsuc (sym (N.+-suc m n)) ∙ Z.negsuc+ m (N.suc n)
sub : ∀ x y → to (x M.- y) ≡ to x Z.- to y
sub x y = add x (C.neg y) ∙ cong (to x Z.+_) (neg y)
mul : ∀ x y → to (x M.* y) ≡ to x Z.· to y
mul (I.pos m) (I.pos n) = Z.pos·pos m n
mul (I.pos m) (I.negsuc n) = neg _ ∙ cong (Z.-_) (Z.pos·pos m (N.suc n)) ∙ sym (Z.pos·negsuc m n)
mul (I.negsuc m) (I.pos n) = neg _ ∙ cong (Z.-_) (Z.pos·pos (N.suc m) n) ∙ sym (Z.negsuc·pos m n)
mul (I.negsuc m) (I.negsuc n) = Z.pos·pos (N.suc m) (N.suc n) ∙ sym (Z.negsuc·negsuc m n)

point : M.Point → V.V
point (M.pt x y w) = V.v (to x) (to y) (to w)
line : M.Line → V.V
line (M.ln a b c) = V.v (to a) (to b) (to c)
raw : V.V → M.Point
raw (V.v x y w) = M.pt (from x) (from y) (from w)
section : ∀ z → point (raw z) ≡ z
section (V.v x y w) = V.xyz (back x) (back y) (back w)
minor : ∀ x y u v → to (x M.* y M.- u M.* v) ≡ to x Z.· to y Z.- to u Z.· to v
minor x y u v = sub (x M.* y) (u M.* v) ∙ cong₂ Z._-_ (mul x y) (mul u v)
join : ∀ p q → line (M.join p q) ≡ V.cross (point p) (point q)
join (M.pt x y w) (M.pt X Y W) = V.xyz (minor y W w Y) (minor w X x W) (minor x Y y X)
move : V.M → M.Point → M.Point
move m p = raw (V.act m (point p))
-- Exact triples. No cancellation, division, or distinct-site premise.
joins : ∀ m p q → line (M.join (move m p) (move m q)) ≡ V.act (V.co m) (line (M.join p q))
joins m p q = join (move m p) (move m q) ∙ cong₂ V.cross (section (V.act m (point p))) (section (V.act m (point q))) ∙ V.joins m (point p) (point q) ∙ cong (V.act (V.co m)) (sym (join p q))
