{-# OPTIONS --safe --cubical #-}
module PGAIndexedRouteCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import Agda.Builtin.Sigma using (Σ; _,_)
open import PGAMonotoneGridJourney using (Path; start; east; north)
import PGAMarkedReflection as M
import PGAFrameAscentCheck as Ref
import PGAObservedSixMoveRoute as R
import PGAIndexedRoute as I
open import PGAObserved34Step using (unbox)

module P = I.Protocol Ref.chart M.p M.q true

EN NE : Path 1 1
EN = north (east start)
NE = east (north start)
data Empty : Set where
separate : EN ≡ NE → Empty
separate ()

seed = P.seed R.begin-ok
via-EN : P.Checked EN (unbox R.singleton)
via-EN = P.n (P.e seed refl R.rim-E refl) refl R.single-ok refl
via-NE : P.Checked NE (unbox R.singleton)
via-NE = P.e (P.n seed refl R.rim-N refl) refl R.single-ok refl
suffix : Path 1 1 → Path 3 3
suffix p = north (east (north (east p)))
finish : ∀ {p} → P.Checked p (unbox R.singleton) → P.Checked (suffix p) (unbox R.peak)
finish c = P.n (P.e (P.n (P.e c refl R.segment-ok refl) refl R.pent-ok refl) refl R.eight-ok refl) refl R.peak-ok refl

data FirstSquare : Set where east-first north-first : FirstSquare
prefix : FirstSquare → Path 1 1
prefix east-first = EN
prefix north-first = NE
certified : ∀ a → P.Checked (suffix (prefix a)) (unbox R.peak)
certified east-first = finish via-EN
certified north-first = finish via-NE
path = λ (a : FirstSquare) → suffix (prefix a)
peak : ∀ a → P.advance (path a) P.begin ≡ just (unbox R.peak)
peak a = P.up-ok (certified a)
audit : (a : FirstSquare) → P.audit 3 3 (unbox R.peak) ≡ true
audit a = P.endpoint (certified a)
return : ∀ a → P.tour (path a) P.begin ≡ P.begin
return a = P.once (certified a)
double : ∀ a b → P.tour (path b) (P.tour (path a) P.begin) ≡ P.begin
double a b = P.twice (certified a) (certified b)

-- A concrete regression for the limit of this implementation. A partial
-- interpreter returning nothing is NOT an ascent or a successful return.
missing : Path 3 3
missing = east (east (east (north (north (north start)))))
failed : P.advance missing P.begin ≡ nothing
failed = refl

All : Set
All = (p : Path 3 3) → Σ P.State (P.Checked p)
no-just : ∀ {s : P.State} → nothing ≡ just s → Empty
no-just ()
not-yet : All → Empty
not-yet f with f missing
... | s , c = no-just (P.up-ok c)
