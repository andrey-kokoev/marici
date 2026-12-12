{-# OPTIONS --safe --cubical #-}
module PGAOffDiagonalPeakCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PGAOffDiagonalDeduction as New
import PGAObserved34Step as Old
import PGAMarkedReflection as M
import PGAClosureStages as Peak
import PGAClosedJourney as D
import PGAPartnerClosure as K
import PGAInheritedRelation as I

-- Check compatibility with the independently computed 17-site table.
-- The table is used only in this test. The off-diagonal move does not read it.
module W = Old.W
s = Old.unbox New.lifted
xs = W.State.sites s
present : M.all (W.G.has Peak.xs) xs ≡ true
present = refl
observe : W.Rel
observe x y = K.at Peak.t₁₀ (D.index x Peak.xs) (D.index y Peak.xs)
agree : I.agrees xs (W.State.obs s) observe ≡ true
agree = refl

-- The earlier baseline-reflection construction passes its standalone
-- [3,4] test but its support cannot be retained in this geometric peak.
old-support : M.all (W.G.has Peak.xs) (W.State.sites (Old.unbox Old.lifted)) ≡ false
old-support = refl
