{-# OPTIONS --cubical --safe #-}
module RetainedTourDouble where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import PairForwardSeed as P
import SewnCornerSpoke as S
import TipBankContinuation as T
import MarkedRimPanel as M
import DetourTourRecovery as D
import OpenedBoundaryBank as O

-- Use the old incidence without dropping a single tour. D.recover is
-- the independent audit identifying this incidence with the tour readout.
source = M.edge
fromTours : O.every S.sites (λ x → O.every S.sites (λ y → P.iff (D.read x y) (source x y))) ≡ true
fromTours = D.recover

data Site : Set where
  left right : S.Site → Site
  north south : Site

-- Sign reversal only on links between sheets. Twins have the opposite
-- of the source loop convention (red), not loops on the new carrier.
edge : Site → Site → Bool
edge (left x) (left y) = source x y
edge (right x) (right y) = source x y
edge (left x) (right y) = S.not (source x y)
edge (right y) (left x) = S.not (source x y)
edge north (left _) = true
edge (left _) north = true
edge south (right _) = true
edge (right _) south = true
edge _ _ = false
retainLeft : ∀ x y → edge (left x) (left y) ≡ source x y
retainLeft x y = refl
retainRight : ∀ x y → edge (right x) (right y) ≡ source x y
retainRight x y = refl

-- An exact check on the smaller carrier of the only mixed obstruction:
-- a monochrome triangle and a same-color pair opposite to all of it.
hit : Bool → S.Site → S.Site → Bool
hit k x y = P.and (S.not (T.eq x y)) (P.iff k (source x y))
common : Bool → S.Site → S.Site → S.Site → List S.Site
common k a b c = T.filter (λ z → P.and (hit k a z) (P.and (hit k b z) (hit k c z))) S.sites
pairedOpposite : Bool → List S.Site → Bool
pairedOpposite k (x ∷ y ∷ []) = hit (S.not k) x y
pairedOpposite _ _ = false
checkTriangles : Bool → Bool
checkTriangles k = O.every S.sites (λ a → O.every S.sites (λ b → O.every S.sites (λ c →
 P.or (S.not (P.and (hit k a b) (P.and (hit k b c) (hit k a c))))
      (pairedOpposite k (common (S.not k) a b c)))))
triangleLaw : P.and (checkTriangles true) (checkTriangles false) ≡ true
triangleLaw = refl

sites = north ∷ south ∷ (O.map left S.sites O.++ O.map right S.sites)
contacts : Bool → Site → List Site → List Site
contacts k x [] = []
contacts k x (y ∷ ys) with P.iff k (edge x y)
... | true = y ∷ contacts k x ys
... | false = contacts k x ys
some : List Site → Bool
some [] = false
some (_ ∷ _) = true
extend : Bool → (List Site → Bool) → List Site → Bool
extend k test [] = false
extend k test (x ∷ xs) = P.or (test (contacts k x xs)) (extend k test xs)
five : Bool → Bool
five k = extend k (extend k (extend k (extend k some))) sites
legal : P.and (S.not (five true)) (S.not (five false)) ≡ true
legal = refl
