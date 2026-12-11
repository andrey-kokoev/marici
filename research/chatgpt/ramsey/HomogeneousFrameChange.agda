{-# OPTIONS --cubical --safe #-}
module HomogeneousFrameChange where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing
open import Cubical.Tactics.CommRingSolver

module Coordinates (R : CommRing ℓ-zero) where
  open CommRingStr (snd R)
  K = fst R
  record V : Type where
    constructor v
    field x y z : K
  open V
  xyz : ∀ {p q} → x p ≡ x q → y p ≡ y q → z p ≡ z q → p ≡ q
  xyz a b c i = v (a i) (b i) (c i)
  scale : K → V → V
  scale s p = v (s · x p) (s · y p) (s · z p)
  dot : V → V → K
  dot p q = x p · x q + y p · y q + z p · z q
  cross : V → V → V
  cross p q = v (y p · z q - z p · y q) (z p · x q - x p · z q) (x p · y q - y p · x q)
  record M : Type where
    constructor cols
    field a b c : V
  open M
  act : M → V → V
  act m p = v (row x) (row y) (row z) where
    row : (V → K) → K
    row h = h (a m) · x p + h (b m) · y p + h (c m) · z p
  adj : M → V → V
  adj m p = v (dot (cross (b m) (c m)) p) (dot (cross (c m) (a m)) p) (dot (cross (a m) (b m)) p)
  det : M → K
  det m = dot (cross (b m) (c m)) (a m)
  abstract
    cancel : ∀ m p → act m (adj m p) ≡ scale (det m) p
    cancel m p = xyz (solve! R) (solve! R) (solve! R)
    cancel′ : ∀ m p → adj m (act m p) ≡ scale (det m) p
    cancel′ m p = xyz (solve! R) (solve! R) (solve! R)
  -- Cofactor columns give the dual action on line coordinates.
  co : M → M
  co m = cols (cross (b m) (c m)) (cross (c m) (a m)) (cross (a m) (b m))
  abstract
    joins : ∀ m p q → cross (act m p) (act m q) ≡ act (co m) (cross p q)
    joins m p q = xyz (solve! R) (solve! R) (solve! R)
    meets : ∀ m l k → cross (act (co m) l) (act (co m) k) ≡ scale (det m) (act m (cross l k))
    meets m l k = xyz (solve! R) (solve! R) (solve! R)
    incidence : ∀ m p l → dot (act m p) (act (co m) l) ≡ det m · dot p l
    incidence m p l = solve! R
  adjMatrix : M → M
  adjMatrix m = cols (v (x (a (co m))) (x (b (co m))) (x (c (co m)))) (v (y (a (co m))) (y (b (co m))) (y (c (co m)))) (v (z (a (co m))) (z (b (co m))) (z (c (co m))))
  abstract
    -- The function adj is multiplication by this explicit matrix.
    matrixAdj : ∀ m p → act (adjMatrix m) p ≡ adj m p
    matrixAdj m p = xyz (solve! R) (solve! R) (solve! R)
  record Frame : Type where
    constructor frame
    field base : M
          fourth : V
    w = adj base fourth
    chart = cols (scale (x w) (a base)) (scale (y w) (b base)) (scale (z w) (c base))
  open Frame
  unit = v 1r 1r 1r
  abstract
    weightedDet : ∀ m s t u → det (cols (scale s (a m)) (scale t (b m)) (scale u (c m))) ≡ ((s · t) · u) · det m
    weightedDet m s t u = solve! R
    sumCols : ∀ m p → act (cols (scale (x p) (a m)) (scale (y p) (b m)) (scale (z p) (c m))) unit ≡ act m p
    sumCols m p = xyz (solve! R) (solve! R) (solve! R)
  fourthImage : ∀ f → act (chart f) unit ≡ scale (det (base f)) (fourth f)
  fourthImage f = sumCols (base f) (w f) ∙ cancel (base f) (fourth f)
  change : Frame → Frame → V → V
  change f g p = act (chart g) (adj (chart f) p)
  abstract
    linear : ∀ m s p → act m (scale s p) ≡ scale s (act m p)
    linear m s p = xyz (solve! R) (solve! R) (solve! R)
  -- Three coordinate axes and (1,1,1) name the four canonical points.
  data Name : Type where A B H Q : Name
  canonical : Name → V
  canonical A = v 1r 0r 0r
  canonical B = v 0r 1r 0r
  canonical H = v 0r 0r 1r
  canonical Q = unit
  raw : Frame → Name → V
  raw f A = a (base f)
  raw f B = b (base f)
  raw f H = c (base f)
  raw f Q = fourth f
  weight : Frame → Name → K
  weight f A = x (w f)
  weight f B = y (w f)
  weight f H = z (w f)
  weight f Q = det (base f)
  abstract
    axisA : ∀ m → act m (canonical A) ≡ a m
    axisA m = xyz (solve! R) (solve! R) (solve! R)
    axisB : ∀ m → act m (canonical B) ≡ b m
    axisB m = xyz (solve! R) (solve! R) (solve! R)
    axisH : ∀ m → act m (canonical H) ≡ c m
    axisH m = xyz (solve! R) (solve! R) (solve! R)
    dualLinear : ∀ m s p → adj m (scale s p) ≡ scale s (adj m p)
    dualLinear m s p = xyz (solve! R) (solve! R) (solve! R)
  namedImage : ∀ f n → act (chart f) (canonical n) ≡ scale (weight f n) (raw f n)
  namedImage f A = axisA (chart f)
  namedImage f B = axisB (chart f)
  namedImage f H = axisH (chart f)
  namedImage f Q = fourthImage f
  chartImage : ∀ f g p → change f g (act (chart f) p) ≡ scale (det (chart f)) (act (chart g) p)
  chartImage f g p = cong (act (chart g)) (cancel′ (chart f) p) ∙ linear (chart g) _ p
  namedChange : ∀ f g n → scale (weight f n) (change f g (raw f n)) ≡ scale (det (chart f)) (scale (weight g n) (raw g n))
  namedChange f g n = sym (linear (chart g) _ _) ∙ cong (act (chart g)) (sym (dualLinear (chart f) _ _)) ∙ cong (change f g) (sym (namedImage f n)) ∙ chartImage f g (canonical n) ∙ cong (scale (det (chart f))) (namedImage g n)
  inverseImage : ∀ f g p → change g f (change f g p) ≡ scale (det (chart g)) (scale (det (chart f)) p)
  inverseImage f g p = chartImage g f (adj (chart f) p) ∙ cong (scale (det (chart g))) (cancel (chart f) p)
