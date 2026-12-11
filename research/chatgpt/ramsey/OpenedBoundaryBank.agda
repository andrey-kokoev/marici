{-# OPTIONS --cubical --safe #-}
module OpenedBoundaryBank where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
import CompletedPivotFrame as F
import ConeHistoryEight as H
import ReadMarkedRim as R
import SewnCornerSpoke as S
open import PairSeedReplay using (Lift; old; arm; hub; embed)
open import PentagonForwardMark using (north; east; south; west)
open import PathHubBankObstruction using (all)
open P using (and; or; iff)
open import SewnCornerSpoke using (not)

-- Read the nonroot path from the old incidence. Fuel is the site list,
-- not the output length. Neither ambiguity nor a missing successor is
-- resolved by the serialization order.
data WalkResult (X : Set) : Set where
  done : List X → WalkResult X
  branch exhausted : WalkResult X
prepend : ∀ {X} → X → WalkResult X → WalkResult X
prepend x (done xs) = done (x ∷ xs)
prepend _ branch = branch
prepend _ exhausted = exhausted
finished : ∀ {X} → WalkResult X → Bool
finished (done _) = true
finished _ = false
contents : ∀ {X} (w : WalkResult X) → finished w ≡ true → List X
contents (done xs) _ = xs
contents branch ()
contents exhausted ()

-- Index for dependent types (Pos and Role), NOT a successful read.
-- At a failed index no transition may use the candidate bank.
layoutIndex : ∀ {X} → WalkResult X → List X
layoutIndex (done xs) = xs
layoutIndex _ = []

module Open {X : Set} (eq edge : X → X → Bool) (sites : List X) (root tip : X) where
  data Choice : Set where none many : Choice ; one : X → Choice
  choose : (X → Bool) → List X → Choice
  choose f [] = none
  choose f (x ∷ xs) with f x
  ... | false = choose f xs
  ... | true with choose f xs
  ...   | none = one x
  ...   | _ = many
  tailPath : List X → X → X → WalkResult X
  tailPath [] prev x = exhausted
  tailPath (_ ∷ fuel) prev x with choose (λ z → and (not (or (eq z root) (eq z prev))) (edge x z)) sites
  ... | one z = prepend z (tailPath fuel x z)
  ... | none = done []
  ... | many = branch
  opened = tailPath sites root tip
  rest = layoutIndex opened

-- Positions in the nonempty opened path; no independent sector set.
data Pos {X : Set} : List X → Set where
  here : ∀ {xs} → Pos xs
  more : ∀ {x xs} → Pos xs → Pos (x ∷ xs)

data Role (D : Set) : Set where corner spoke : D → Role D
map : ∀ {A B : Set} → (A → B) → List A → List B
map f [] = []
map f (x ∷ xs) = f x ∷ map f xs
_++_ : ∀ {A : Set} → List A → List A → List A
[] ++ ys = ys
(x ∷ xs) ++ ys = x ∷ (xs ++ ys)
every : ∀ {X : Set} → List X → (X → Bool) → Bool
every [] f = true
every (x ∷ xs) f = and (f x) (every xs f)
positions : ∀ {X : Set} (xs : List X) → List (Pos xs)
positions [] = here ∷ []
positions (x ∷ xs) = here ∷ map more (positions xs)
eq : ∀ {X xs ys} → Pos {X} xs → Pos {X} ys → Bool
eq here here = true
eq (more i) (more j) = eq i j
eq _ _ = false
last : ∀ {X} (xs : List X) → Pos xs
last [] = here
last (x ∷ xs) = more (last xs)
nextTo matched : ∀ {X xs ys} → Pos {X} xs → Pos {X} ys → Bool
nextTo here (more here) = true
nextTo (more here) here = true
nextTo (more i) (more j) = nextTo i j
nextTo _ _ = false
matched here (more here) = true
matched (more here) here = true
matched (more (more i)) (more (more j)) = matched i j
matched _ _ = false

module Prepare {X : Set} (xs : List X) where
  D = Pos xs
  V = Role D
  ds = positions xs
  sites = map corner ds ++ map spoke ds
  some : (D → Bool) → Bool
  some f = not (every ds (λ i → not (f i)))
  rim : D → D → Bool
  rim i j = and (not (eq i j)) (or (nextTo i j) (or (and (eq (here {xs = xs}) i) (eq (last xs) j)) (and (eq (here {xs = xs}) j) (eq (last xs) i))))
  same bank : V → V → Bool
  same (corner i) (corner j) = eq i j
  same (spoke i) (spoke j) = eq i j
  same _ _ = false
  bank (corner i) (corner j) = rim i j
  bank (corner i) (spoke j) = and (eq i j) (some (rim i))
  bank (spoke j) (corner i) = and (eq i j) (some (rim i))
  bank (spoke i) (spoke j) = and (not (eq i j)) (or (matched i j) (some (λ k → and (rim i k) (rim k j))))
  module Walk = R.Read same bank (every sites) sites (corner here) (spoke here)

module Grow {X : Set} (eqX edge : X → X → Bool) (sites : List X) (root tip : X) where
  module O = Open eqX edge sites root tip
  open Prepare O.rest public

module Small = Grow P.same (λ x y → P.same (P.other x) y) (P.left ∷ P.right ∷ []) P.left P.right
polar : P.End → Small.V
polar P.left = corner here
polar P.right = spoke here
liftMap : ∀ {X Y} → (X → Y) → Lift X → Lift Y
liftMap f (arm x) = arm (f x)
liftMap f (old x) = old (f x)
liftMap f hub = hub
seedSite : P.Vertex → Lift Small.V
seedSite = λ x → liftMap polar (embed x)
seed : L.seedSites (λ x → L.seedSites (λ y → iff (Small.Walk.Output.edge (seedSite x) (seedSite y)) (P.edge x y))) ≡ true
seed = refl

-- Feed the edge actually generated above back to Grow, in the seed's
-- existing names. The site list deliberately does not follow the walk.
module Large = Grow L.pentEq (λ x y → Small.Walk.Output.edge (seedSite x) (seedSite y))
  (P.hub ∷ P.arm P.left ∷ P.old P.right ∷ P.old P.left ∷ P.arm P.right ∷ []) (P.old P.left) (P.old P.right)
opened : Large.O.rest ≡ (P.arm P.right ∷ P.hub ∷ P.arm P.left ∷ [])
opened = refl
sec : PentagonForwardMark.Direction → Large.D
sec north = here
sec east = more here
sec south = more (more here)
sec west = more (more (more here))
role : H.Vertex → Large.V
role (H.c d) = corner (sec d)
role (H.s d) = spoke (sec d)
bankAgrees : all (λ x → all (λ y → iff (Large.bank (role x) (role y)) (F.completed x y))) ≡ true
bankAgrees = refl

back : ∀ {X xs} → Pos {X} xs → PentagonForwardMark.Direction
back here = north
back (more i) = H.next (back i)
covers : every Large.ds (λ i → eq (sec (back i)) i) ≡ true
covers = refl
finalSite : S.Site → Lift Large.V
finalSite S.pole = hub
finalSite (S.first x) = arm (role x)
finalSite (S.second x) = old (role x)
finalEdge : S.Site → S.Site → Bool
finalEdge x y = Large.Walk.Output.edge (finalSite x) (finalSite y)
module K = S.Check finalEdge
legal : and (not (K.tetra true S.sites)) (not (K.tetra false S.sites)) ≡ true
legal = refl
