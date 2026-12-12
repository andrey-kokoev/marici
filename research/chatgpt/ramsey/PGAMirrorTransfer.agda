{-# OPTIONS --safe --cubical --guardedness #-}
module PGAMirrorTransfer where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
import Cubical.Data.Int as Z
open import Agda.Builtin.Bool
import Agda.Builtin.Int as I
import PGAMarkedReflection as M
import PGARepresentativeMetric as R
import PGALocalSimilarity as L
import PGASegmentTestTransfer as S
import PGAFrameScalePositive as F
import PGAWeightedMetricTransfer as W
open import PGAIntegerFrameJoin using (line; point; section; to; mul; add; minor; join)
open import PGAReduceRepresentative using (nz1)
module V = L.V
open V.V
open Z using (_·_; _+_; _-_)

mirrorV : V.V → V.V → V.V
mirrorV l p = V.v (d · x p - x l · h) (d · y p - y l · h) (d · z p) where
  d = x l · x l + y l · y l
  h = Z.pos 2 · ((x l · x p + y l · y p) + z l · z p)
chart : ∀ l p → point (M.mirror l p) ≡ mirrorV (line l) (point p)
chart (M.ln a b c) (M.pt x y w) = V.xyz (coord x a) (coord y b) (mul d w ∙ cong (_· to w) D) where
  d = a M.* a M.+ b M.* b
  g = a M.* x M.+ b M.* y
  h = I.pos 2 M.* (g M.+ c M.* w)
  D = add (a M.* a) (b M.* b) ∙ cong₂ _+_ (mul a a) (mul b b)
  G = add (a M.* x) (b M.* y) ∙ cong₂ _+_ (mul a x) (mul b y)
  H = mul (I.pos 2) (g M.+ c M.* w) ∙ cong (Z.pos 2 ·_) (add g (c M.* w) ∙ cong₂ _+_ G (mul c w))
  coord : ∀ n i → to (d M.* n M.- i M.* h) ≡ (to a · to a + to b · to b) · to n - to i · (Z.pos 2 · ((to a · to x + to b · to y) + to c · to w))
  coord n i = minor d n i h ∙ cong₂ _-_ (cong (_· to n) D) (cong (to i ·_) H)

hom : ∀ s r l p → mirrorV (V.scale s l) (V.scale r p) ≡ V.scale ((s · s) · r) (mirrorV l p)
hom s r l p = V.xyz (solve! ℤCommRing) (solve! ℤCommRing) (solve! ℤCommRing)
respects : ∀ {l k p q} → L.Rel l k → L.Rel p q → L.Rel (mirrorV l p) (mirrorV k q)
respects {l} {k} {p} {q} (L.rel s t ns nt e) (L.rel r u nr nu g) = L.rel _ _ (W.nonzero-product _ r (W.nonzero-product s s ns ns) nr) (W.nonzero-product _ u (W.nonzero-product t t nt nt) nu) (sym (hom s r l p) ∙ cong₂ mirrorV e g ∙ hom t u k q)

module Matrix (a b k tx ty : Z.ℤ) where
  mat : Bool → V.M
  mat true = V.cols (V.v a b (Z.pos 0)) (V.v (Z.- b) a (Z.pos 0)) (V.v tx ty k)
  mat false = V.cols (V.v a b (Z.pos 0)) (V.v b (Z.- a) (Z.pos 0)) (V.v tx ty k)
  factor = (k · k) · (a · a + b · b)
  law : ∀ h l p → mirrorV (V.act (V.co (mat h)) l) (V.act (mat h) p) ≡ V.scale factor (V.act (mat h) (mirrorV l p))
  law true l p = V.xyz (solve! ℤCommRing) (solve! ℤCommRing) (solve! ℤCommRing)
  law false l p = V.xyz (solve! ℤCommRing) (solve! ℤCommRing) (solve! ℤCommRing)

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (distinct : M.same u v ≡ false) (h : Bool) where
  module T = L.Transfer u v fu fv distinct h
  module K = S.Transfer u v fu fv distinct h
  open K.Sim using (matrix; a; b; k; two)
  module G = Matrix a b k (two · x (point u) · z (point v)) (two · y (point u) · z (point v))
  align : ∀ H → matrix H ≡ G.mat H
  align true = refl
  align false = refl
  Ln : M.Line → M.Line → Type
  Ln l m = L.Rel (V.act (V.co (matrix h)) (line l)) (line m)
  -- A join gives a related line even if the two endpoints coincide.
  join-law : ∀ {p P q Q} → T.Pt p P → T.Pt q Q → Ln (M.join p q) (M.join P Q)
  join-law {p} {P} {q} {Q} e g = subst2 L.Rel (V.joins (matrix h) (point p) (point q) ∙ cong (V.act (V.co (matrix h))) (sym (join p q))) (sym (join P Q)) moved where
    bilinear : ∀ s t p q → V.cross (V.scale s p) (V.scale t q) ≡ V.scale (s · t) (V.cross p q)
    bilinear s t p q = V.xyz (solve! ℤCommRing) (solve! ℤCommRing) (solve! ℤCommRing)
    liftCross : ∀ {a b c d} → L.Rel a b → L.Rel c d → L.Rel (V.cross a c) (V.cross b d)
    liftCross {a} {b} {c} {d} (L.rel r s nr ns i) (L.rel t u nt nu j) = L.rel _ _ (W.nonzero-product r t nr nt) (W.nonzero-product s u ns nu) (sym (bilinear r t a c) ∙ cong₂ V.cross i j ∙ bilinear s u b d)
    moved = liftCross (T.inputs {p} {P} e) (T.inputs {q} {Q} g)
  mirror : ∀ {l m p q} → Ln l m → T.Pt p q → T.Pt (M.mirror l p) (M.mirror m q)
  mirror {l} {m} {p} {q} e g = L.points (subst2 L.Rel (sym (section (T.f (point (M.mirror l p))))) (sym (chart m q)) (L.chain middle (respects e (T.inputs {p} {q} g)))) where
    poly : mirrorV (V.act (V.co (matrix h)) (line l)) (T.f (point p)) ≡ V.scale K.base (T.f (point (M.mirror l p)))
    poly = subst (λ n → mirrorV (V.act (V.co n) (line l)) (V.act n (point p)) ≡ V.scale K.base (V.act n (mirrorV (line l) (point p)))) (sym (align h)) (G.law h (line l) (point p)) ∙ cong (λ u → V.scale K.base (T.f u)) (sym (chart l p))
    middle = L.rel K.base (Z.pos 1) K.base-nz nz1 (sym poly ∙ sym (V.xyz (Z.·IdL _) (Z.·IdL _) (Z.·IdL _)))
