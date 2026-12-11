{-# OPTIONS --cubical --safe #-}
module OpenedTourObstruction where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import TipBankContinuation as T
import OpenedBoundaryBank as O
import SewnCornerSpoke as S
import PairForwardSeed as P
open import PairSeedReplay using (arm)

-- Recompute the marked orbit, keeping the sites, not only its length.
-- Drop the root; use the tip as the implicit first sector of Prepare.
trace : List S.Site → S.Site → S.Site → List S.Site
trace [] x y = []
trace (_ ∷ fuel) x y with T.At.candidates x y
... | z ∷ [] = x ∷ trace fuel y z
... | _ = []
remainder : List S.Site → List S.Site
remainder (_ ∷ _ ∷ zs) = zs
remainder _ = []
module Next = O.Prepare (remainder (trace S.sites T.root T.tip))

-- Skip a corner between chosen corners. No chosen pair is a rim edge,
-- including across the cut. These are distinct vertices of the red bank.
a b c d e : Next.D
a = O.here
b = O.more (O.more O.here)
c = O.more (O.more (O.more (O.more O.here)))
d = O.more (O.more (O.more (O.more (O.more (O.more O.here)))))
e = O.more (O.more (O.more (O.more (O.more (O.more (O.more (O.more O.here)))))))
blank : Next.D → Next.D → Bool
blank i j = S.not (P.or (O.eq i j) (Next.Walk.Output.edge (arm (O.corner i)) (arm (O.corner j))))
clique : List Next.D → Bool
clique [] = true
clique (x ∷ xs) = P.and (O.every xs (blank x)) (clique xs)
blueFive : clique (a ∷ b ∷ c ∷ d ∷ e ∷ []) ≡ true
blueFive = refl
