{-# OPTIONS --safe --cubical #-}
module PGAFrameWinnerCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.Maybe
open import Agda.Builtin.List
open import PGAFrameAscentCheck using (chart; module Test)
import PGAMarkedReflection as M
import PGAFrameNearestLaw as N
import PGAAbstractJourney as A

module W = A.Walk chart
module Law = N.Theorem chart
open A.Plane chart

-- Read the proposed winner at a specified index. Verify its comparisons
-- against all other entries. Do not call the boundary reader or nearest.
module Check (test : Point → Bool) (o : Point) where
  module For (w : Point) where
    open Law.Scan test o w
    other : ∀ x → Maybe (Other x)
    other x with test x in e
    ... | false = just (outside e)
    ... | true with same o x in f
    ...   | true = just (origin f)
    ...   | false with closer o w x in a | closer o x w in b
    ...     | true | false = just (farther a b)
    ...     | _ | _ = nothing
    others : ∀ zs → Maybe (Others zs)
    others [] = just nil
    others (x ∷ zs) with other x | others zs
    ... | just a | just b = just (cons a b)
    ... | _ | _ = nothing
  nth : Nat → List Point → Point
  nth _ [] = o
  nth zero (x ∷ _) = x
  nth (suc i) (_ ∷ zs) = nth i zs
  verify : ∀ i zs → Maybe (Law.Scan.Winner test o (nth i zs) zs)
  verify i [] = nothing
  verify zero (x ∷ zs) with test x in a | same o x in b | For.others x zs
  ... | true | false | just t = just (Law.Scan.here a b t)
  ... | _ | _ | _ = nothing
  verify (suc i) (x ∷ zs) with For.other (nth i zs) x | verify i zs
  ... | just a | just t = just (Law.Scan.later a t)
  ... | _ | _ = nothing

ok : ∀ {X : Set} → Maybe X → Bool
ok nothing = false
ok (just x) = true
get : ∀ {X : Set} (v : Maybe X) → ok v ≡ true → X
get (just x) _ = x
module Boundary (zs : List Point) where
  module B = Law.Boundary M.p M.q M.r M.s M.a zs
  module N₀ = Check (perp M.p M.q M.p) M.p
  module R₀ = Check (perp M.p M.q M.q) M.q
  open import ReflectedPGACarrier using (and)
  module S₀ = Check (λ z → and (parallel M.p M.q M.a z) (congruent M.p z M.q z)) M.a
  a = N₀.verify (W.index M.a zs) zs
  r = R₀.verify (W.index M.r zs) zs
  s = S₀.verify (W.index M.s zs) zs
module P = Boundary Test.poly
module X = Boundary Test.xs
poly-read = P.B.recover (get P.a refl) (get P.r refl) (get P.s refl)
peak-read = X.B.recover (get X.a refl) (get X.r refl) (get X.s refl)
