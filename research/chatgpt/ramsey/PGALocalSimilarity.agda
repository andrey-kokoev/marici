{-# OPTIONS --safe --cubical --guardedness #-}
module PGALocalSimilarity where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
import Cubical.Data.Int as Z
import Cubical.Data.Nat as N
import Agda.Builtin.Int as I
open import Agda.Builtin.Bool
import PGAMarkedReflection as M
import ReflectedPGACarrier as C
import PGABoundaryReadback as B
import PGASupportJourney as J
import PGAMarkedSimilarityMatrix as S
import PGAWeightedMetricTransfer as W
import PGAFrameScalePositive as F
open import PGAIntegerFrameJoin using (point; raw; section; to; add; sub; mul; minor; neg)
open import PGARepresentativeMetric using (Common; common; NZ)
open import PGAReduceRepresentative using (reduce-common; nz1)

hand : Bool → Bool → Bool
hand true s = s
hand false true = false
hand false false = true

module Poly (R : CommRing ℓ-zero) where
  module P = W.Polynomial R
  module V = P.V
  open CommRingStr (snd R)
  open V.V
  sign : Bool → fst R → fst R
  sign true j = j
  sign false j = - j
  loc : Bool → fst R → fst R → V.V → V.V → V.V
  loc h i j p q = V.v (((1r + 1r) · x p · z q + i · P.dx p q) - sign h j · P.dy p q)
                      (((1r + 1r) · y p · z q + i · P.dy p q) + sign h j · P.dx p q)
                      ((1r + 1r) · z p · z q)
  homogeneous : ∀ h i j l r p q → loc h i j (V.scale l p) (V.scale r q) ≡ V.scale (l · r) (loc h i j p q)
  homogeneous h i j l r p q = V.xyz (solve! R) (solve! R) (solve! R)
  module Frame (a b k tx ty : fst R) where
    open P.Map a b k tx ty using (f)
    law : ∀ h s i j p q → loc (hand h s) i j (f h p) (f h q) ≡ V.scale k (f h (loc s i j p q))
    law true true i j p q = V.xyz (solve! R) (solve! R) (solve! R)
    law true false i j p q = V.xyz (solve! R) (solve! R) (solve! R)
    law false true i j p q = V.xyz (solve! R) (solve! R) (solve! R)
    law false false i j p q = V.xyz (solve! R) (solve! R) (solve! R)

module P = Poly ℤCommRing
module V = P.V
-- Work on vectors while composing witnesses; convert at the chart boundary.
record Rel (p q : V.V) : Type where
  constructor rel
  field l r : Z.ℤ
        L : NZ l
        R : NZ r
        eq : V.scale l p ≡ V.scale r q
vectors : ∀ {p q} → Common p q → Rel (point p) (point q)
vectors (common l r L R e) = rel l r L R (sym (section _) ∙ cong point e ∙ section _)
points : ∀ {p q} → Rel (point p) (point q) → Common p q
points (rel l r L R e) = common l r L R (cong raw e)
rev : ∀ {p q} → Rel p q → Rel q p
rev (rel l r L R e) = rel r l R L (sym e)
assoc : ∀ a b p → V.scale (a Z.· b) p ≡ V.scale a (V.scale b p)
assoc a b p = V.xyz (solve! ℤCommRing) (solve! ℤCommRing) (solve! ℤCommRing)
chain : ∀ {p q u} → Rel p q → Rel q u → Rel p u
chain {p} {q} {u} (rel a b A B e) (rel c d C D f) = rel _ _ (W.nonzero-product c a C A) (W.nonzero-product b d B D) (assoc c a p ∙ cong (V.scale c) e ∙ sym (assoc c b q) ∙ cong (λ z → V.scale z q) (Z.·Comm c b) ∙ assoc b c q ∙ cong (V.scale b) f ∙ sym (assoc b d u))
map-rel : ∀ m {p q} → Rel p q → Rel (V.act m p) (V.act m q)
map-rel m (rel a b A B e) = rel a b A B (sym (V.linear m a _) ∙ cong (V.act m) e ∙ V.linear m b _)
loc-rel : ∀ s i j {p q u v} → Rel p u → Rel q v → Rel (P.loc s i j p q) (P.loc s i j u v)
loc-rel s i j (rel a b A B e) (rel c d C D f) = rel _ _ (W.nonzero-product a c A C) (W.nonzero-product b d B D) (sym (P.homogeneous s i j a c _ _) ∙ cong₂ (P.loc s i j) e f ∙ P.homogeneous s i j b d _ _)

sign : Bool → I.Int → I.Int
sign true a = a
sign false a = C.neg a
reduced : Bool → M.Point → M.Point → N.ℕ → N.ℕ → M.Point
reduced h p@(M.pt x y w) q@(M.pt X Y W) i j = J.reduce ((I.pos 2 M.* x M.* W M.+ I.pos i M.* B.dx p q) M.- s M.* B.dy p q) ((I.pos 2 M.* y M.* W M.+ I.pos i M.* B.dy p q) M.+ s M.* B.dx p q) (I.pos 2 M.* w M.* W) where
  s = sign h (I.pos j)
reduced-vector : ∀ h p q i j → Rel (point (reduced h p q i j)) (P.loc h (Z.pos i) (Z.pos j) (point p) (point q))
reduced-vector h p@(M.pt x y w) q@(M.pt X Y W) i j = subst (Rel _) path (vectors (reduce-common _ _ _)) where
  sig : ∀ h → to (sign h (I.pos j)) ≡ P.sign h (Z.pos j)
  sig true = refl
  sig false = neg _
  sx = sign h (I.pos j)
  dx = B.dx p q
  dy = B.dy p q
  base : ∀ n → to (I.pos 2 M.* n M.* W) ≡ Z.pos 2 Z.· to n Z.· to W
  base n = mul (I.pos 2 M.* n) W ∙ cong (Z._· to W) (mul (I.pos 2) n)
  combine : ∀ n d → to (I.pos 2 M.* n M.* W M.+ I.pos i M.* d) ≡ (Z.pos 2 Z.· to n Z.· to W) Z.+ (Z.pos i Z.· to d)
  combine n d = add (I.pos 2 M.* n M.* W) (I.pos i M.* d) ∙ cong₂ Z._+_ (base n) (mul (I.pos i) d)
  ex = minor X w x W
  ey = minor Y w y W
  path : point (M.pt ((I.pos 2 M.* x M.* W M.+ I.pos i M.* dx) M.- sx M.* dy) ((I.pos 2 M.* y M.* W M.+ I.pos i M.* dy) M.+ sx M.* dx) (I.pos 2 M.* w M.* W)) ≡ P.loc h (Z.pos i) (Z.pos j) (point p) (point q)
  path = V.xyz (sub (I.pos 2 M.* x M.* W M.+ I.pos i M.* dx) (sx M.* dy) ∙ cong₂ Z._-_ (combine x dx ∙ cong (λ z → _ Z.+ (Z.pos i Z.· z)) ex) (mul sx dy ∙ cong₂ Z._·_ (sig h) ey)) (add (I.pos 2 M.* y M.* W M.+ I.pos i M.* dy) (sx M.* dx) ∙ cong₂ Z._+_ (combine y dy ∙ cong (λ z → _ Z.+ (Z.pos i Z.· z)) ey) (mul sx dx ∙ cong₂ Z._·_ (sig h) ex)) (base w)

local-vector : ∀ h p q i j → Rel (point (J.local h p q i j)) (P.loc h (Z.pos i) (Z.pos j) (point p) (point q))
local-vector true (M.pt x y w) (M.pt X Y W) i j = reduced-vector true (M.pt x y w) (M.pt X Y W) i j
local-vector false (M.pt x y w) (M.pt X Y W) i j = reduced-vector false (M.pt x y w) (M.pt X Y W) i j

-- The chart always uses positive hand for midpoint; its turn coefficient is zero.
mid-hand : ∀ s p q → J.local s p q 1 0 ≡ J.local true p q 1 0
mid-hand true p q = refl
mid-hand false p q = refl

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (different : M.same u v ≡ false) (h : Bool) where
  open S.Build u v using (matrix; apply; a; b; k; two)
  module Marks = W.Marks u v fu fv different
  module G = P.Frame a b k (two Z.· V.V.x (point u) Z.· V.V.z (point v)) (two Z.· V.V.y (point u) Z.· V.V.z (point v))
  f = V.act (matrix h)
  Pt : M.Point → M.Point → Type
  Pt p q = Common (apply h p) q
  inputs : ∀ {p q} → Pt p q → Rel (f (point p)) (point q)
  inputs {p} e = subst (λ z → Rel z _) (section (f (point p))) (vectors e)
  local-law : ∀ s i j {p q X Y} → Pt p X → Pt q Y → Pt (J.local s p q i j) (J.local (hand h s) X Y i j)
  local-law s i j {p} {q} {X} {Y} e g = points (subst (λ z → Rel z _) (sym (section (f _))) result) where
    src = P.loc s (Z.pos i) (Z.pos j) (point p) (point q)
    tgt = P.loc (hand h s) (Z.pos i) (Z.pos j)
    poly : tgt (f (point p)) (f (point q)) ≡ V.scale k (f src)
    poly = (λ t → tgt (align h (point p) t) (align h (point q) t)) ∙ G.law h s (Z.pos i) (Z.pos j) (point p) (point q) ∙ cong (V.scale k) (sym (align h src)) where
      align : ∀ H z → V.act (matrix H) z ≡ Marks.T.f H z
      align true z = refl
      align false z = refl
    middle : Rel (f src) (tgt (f (point p)) (f (point q)))
    middle = rel k (Z.pos 1) Marks.k-nz nz1 (sym poly ∙ sym (V.xyz (Z.·IdL _) (Z.·IdL _) (Z.·IdL _)))
    result = chain (map-rel (matrix h) (local-vector s p q i j)) (chain middle (chain (loc-rel (hand h s) (Z.pos i) (Z.pos j) (inputs {p} {X} e) (inputs {q} {Y} g)) (rev (local-vector (hand h s) X Y i j))))

  midpoint : ∀ {p q X Y} → Pt p X → Pt q Y → Pt (J.local true p q 1 0) (J.local true X Y 1 0)
  midpoint {p} {q} {X} {Y} e g = subst (Pt (J.local true p q 1 0)) (mid-hand (hand h true) X Y) (local-law true 1 0 {p} {q} e g)
  near : ∀ {p q X Y} → Pt p X → Pt q Y → Pt (J.local true p q 0 2) (J.local (hand h true) X Y 0 2)
  near {p} {q} = local-law true 0 2 {p} {q}
  far : ∀ {p q X Y} → Pt p X → Pt q Y → Pt (J.local false q p 0 2) (J.local (hand h false) Y X 0 2)
  far {p} {q} e g = local-law false 0 2 {q} {p} g e
