{-# OPTIONS --cubical --safe #-}
module ConeHistoryReadout where

open import Agda.Builtin.Bool using (true)
open import Agda.Builtin.Equality
import ConeBirthHistory as H
import ProjectiveConeSeed as G
import PairForwardSeed as P

-- Compare independently defined signs: abstract edge vs frame incidence.
allPairs : P.all (λ i → P.all λ j → P.iff
  (H.sign (H.at i) (H.at j)) (G.contact i j)) ≡ true
allPairs = refl

placed : H.Five → G.Point
placed v = G.point (H.slot v)

root : placed (H.retainBase (H.old H.fresh)) ≡ G.A
root = refl
baseTag : placed H.tag ≡ G.B
baseTag = refl
