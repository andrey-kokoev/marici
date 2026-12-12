{-# OPTIONS --safe --cubical #-}
module PGALocalGapRefinementCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGALocalGapRefinement
import PGAMarkedReflection as M
import PGAObservedGrid as Audit
import PGAFrameAscentCheck as Ref
module A = Audit.Test Ref.chart
module W = L.W

-- Count insertions without evaluating coordinates or reading the audit.
refined : Nat → Nat
refined zero = 1
refined (suc n) = suc (suc (refined n))
size : ∀ h l xs → W.length (L.insert h l xs) ≡ refined (W.length xs)
size h l [] = refl
size h l (r ∷ rs) rewrite size h r rs = refl
count : Nat → Nat
count zero = 0
count (suc n) = refined (count n)
plusS : ∀ i j → i + suc j ≡ suc (i + j)
plusS zero j = refl
plusS (suc i) j rewrite plusS i j = refl
length-up : ∀ {i j} (p : Path i j) → W.length (W.State.sites (up p W.start)) ≡ count (i + j)
length-up start = refl
length-up (east p) rewrite size true M.p (W.State.sites (up p W.start)) | length-up p = refl
length-up (north {i} {j} p) rewrite size false M.p (W.State.sites (up p W.start)) | length-up p | plusS i j = refl
peak-size : (p : Path 3 3) → W.length (W.State.sites (up p W.start)) ≡ 63
peak-size = length-up
not-peak : (p : Path 3 3) → A.check Audit.four Audit.four (up p W.start) ≡ false
not-peak p rewrite peak-size p = refl
