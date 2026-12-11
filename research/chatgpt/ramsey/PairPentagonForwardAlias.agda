{-# OPTIONS --cubical --safe #-}
module PairPentagonForwardAlias where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
open import IsolatedGraphMove

data Site : Set where live a b : Site
-- Both names select the same live position. Comparing the names alone
-- gives the wrong answer about whether the graph has a marked edge.
eq edge : Site → Site → Bool
eq a b = false
eq b a = false
eq _ _ = true
edge a b = true
edge b a = true
edge _ _ = false
alias = J.graph Site eq edge (live ∷ []) (J.arc a b)
same : Site → Site → Bool
same live live = true
same a a = true
same b b = true
same _ _ = false
genuine = J.graph Site same edge (a ∷ b ∷ []) (J.arc a b)

-- The original failure is still reproducible below the corrected gate.
-- Do not weaken the input until the regression is merely a stale name.
nameEdge : edge a b ≡ true
nameEdge = refl
bothSelectLive : eq a live ≡ eq b live
bothSelectLive = refl
unguardedGrowth : R.Step.up eq edge (live ∷ []) a b ≡ J.to (R.Output.result ([] {A = Site}))
unguardedGrowth = refl
invalidArc : J.View.valid alias ≡ false
invalidArc = refl
noGrowth : R.up alias ≡ J.invalid
noGrowth = refl
noCut : R.down alias ≡ J.invalid
noCut = refl
noFalseMatch : J.match alias genuine ≡ false
noFalseMatch = refl
noFalseMatch′ : J.match genuine alias ≡ false
noFalseMatch′ = refl
genuineGrowth : R.up genuine ≡ J.to (R.Output.result ([] {A = Site}))
genuineGrowth = refl
