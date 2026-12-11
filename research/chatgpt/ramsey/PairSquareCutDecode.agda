{-# OPTIONS --cubical --safe #-}
module PairSquareCutDecode where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (_+_; _*_; _-_)
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import SmallTransitionLaws as Laws
import PairForwardSeed as P
import BareDiagonalIncidence as D
import PairPentagonLink as L

-- Pair-adapted frame: the live root is (0,0), the live tip is (1,0),
-- and the positive quarter-turn of the unit displacement is (0,1).
-- Homogeneous coordinates keep the midpoint construction exact.
p q a b : D.Point
p = D.pt 0 0 1
q = D.pt 1 0 1
raise : D.Point → D.Point
raise (D.pt x y w) = D.pt x (y + w) w
a = raise p
b = raise q
mid : D.Point → D.Point → D.Point
mid (D.pt x y w) (D.pt u v t) = D.pt (x * t + u * w) (y * t + v * w) (2 * w * t)
vertex : P.Pos → D.Point
vertex P.p0 = p
vertex P.p1 = q
vertex P.p2 = mid q b
vertex P.p3 = mid b a
vertex P.p4 = a
-- Homogeneous join for this oriented cut: the two left coefficients
-- and the right constant are nonnegative. Not a general signed join.
cutJoin : D.Point → D.Point → D.Line
cutJoin (D.pt x y w) (D.pt u v t) = D.ln (w * v - y * t) (x * t - w * u) (x * v - y * u)
cutLine = cutJoin (vertex P.p2) (vertex P.p3)
cutEquation : cutLine ≡ D.ln 2 2 3
cutEquation = refl
support : P.Pos → D.Line
support P.p0 = D.ln 0 1 0
support P.p1 = D.ln 1 0 1
support P.p2 = cutLine
support P.p3 = D.ln 0 1 1
support P.p4 = D.ln 1 0 0
contact : P.Pos → P.Pos → Bool
contact i j with P.eq i j
... | true = false
... | false = D.some (λ k → P.and (D.incident (support k) (vertex i)) (D.incident (support k) (vertex j)))
-- Enumeration is only a serialization; the edge function reads incidence.
decoded = J.graph P.Pos P.eq contact (P.p3 ∷ P.p4 ∷ P.p2 ∷ P.p0 ∷ P.p1 ∷ []) (J.arc P.p0 P.p1)
model : Iso decoded R.birthPent
model = record { f = L.copy₅ ; inv = L.copy₅ ; left = L.five _ refl refl refl refl refl ; right = L.five _ refl refl refl refl refl
  ; markKind = refl ; marks = L.five _ refl refl refl refl refl ; edges = L.five _
    (L.five _ refl refl refl refl refl) (L.five _ refl refl refl refl refl)
    (L.five _ refl refl refl refl refl) (L.five _ refl refl refl refl refl)
    (L.five _ refl refl refl refl refl) }

record Agreement (g : J.Graph) : Set₁ where
  field out : J.Graph
        computed : R.up g ≡ J.to out
        agrees : Iso decoded out

pairDecode : ∀ g → J.View.valid g ≡ true → Iso R.birthPair g → Agreement g
pairDecode g ok i = record { out = out ; computed = moved ; agrees = compose model class } where
  open Laws.Leg (Laws.up25 g ok i)
