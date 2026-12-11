{-# OPTIONS --cubical --safe #-}
module DoublePoleExclusion where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import RetainedTourDouble as D
import MarkedRimPanel as M
import SewnCornerSpoke as S
import ConeHistoryEight as H
open import PentagonForwardMark using (north; east)
import PairForwardSeed as P
open import TipBankContinuation using (eq)

data Sheet : Set where left right : Sheet
put : Sheet → S.Site → D.Site
put left = D.left
put right = D.right
-- side is the sheet the guest sees in red. These are the only two rows
-- found by the separate bare-sheet audit. No pole-to-pole link is read.
pole : Sheet → D.Site
pole left = D.north
pole right = D.south
sheetFor : Sheet → Bool → Sheet
sheetFor s true = s
sheetFor left false = right
sheetFor right false = left
x y : Bool → S.Site
x true = S.first (H.c north)
x false = S.second (H.c north)
y true = S.first (H.c east)
y false = S.second (H.c east)
-- A triangle in the sheet of the chosen link color completes a five.
block : Sheet → Bool → Bool
block side k = P.and distinct (P.and (same (D.edge a b)) (P.and (same (D.edge b c)) (P.and (same (D.edge a c))
               (P.and (contact a) (P.and (contact b) (contact c)))))) where
  distinct = S.not (P.or (eq S.pole (x k)) (P.or (eq S.pole (y k)) (eq (x k) (y k))))
  i = put (sheetFor side k)
  a = i S.pole
  b = i (x k)
  c = i (y k)
  same = P.iff k
  contact : D.Site → Bool
  contact z = same (D.edge (pole side) z)
duplicatePoleBlocked : ∀ side k → block side k ≡ true
duplicatePoleBlocked left true = refl
duplicatePoleBlocked left false = refl
duplicatePoleBlocked right true = refl
duplicatePoleBlocked right false = refl
