{-# OPTIONS --safe --cubical #-}
module PGAExposedSideGrowth where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Int using (pos)
import PGAAbstractJourney as A
import PGAAbstractFrameCheck as T
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import ReflectedPGACarrier as C
import PGAPartnerClosure as K

-- Carrier experiment. No colors or layer numbers. An exposed side has no
-- third site on its line and all other sites strictly on one side.
module Growth (plane : A.Plane) where
  open A.Plane plane
  module W = A.Walk plane
  module Rule (left : Point → Point → Point → Bool) (hand : Bool) where
    exposed : List Point → Point → Point → Bool
    exposed xs a b = C.and (K.not (same a b)) (C.or (one a b) (one b a)) where
      one : Point → Point → Bool
      one u v = M.all (λ z → C.or (C.or (same u z) (same v z)) (left u v z)) xs
    axes : Point → Point → List Point → List Line
    axes p q xs = rows xs where
      row : Point → List Point → List Line
      row a [] = []
      row a (b ∷ bs) with W.pair p q a b | exposed xs a b
      ... | false | true = join a b ∷ row a bs
      ... | _ | _ = row a bs
      rows : List Point → List Line
      rows [] = []
      rows (a ∷ as) = row a as M.++ rows as
    -- The marked side supplies its cut square. All other exposed sides
    -- supply mirrors of the input. Both clauses contribute at every size.
    -- order is a permutation of xs; it sets the order of the mirror rows.
    carrier : Point → Point → List Point → List Point → List Point
    carrier p q xs order = W.unique (frame M.++ W.images xs (axes p q order)) where
      near = turn hand p q
      far = turn (K.not hand) q p
      frame = midpoint q far ∷ midpoint far near ∷ near ∷ []
    grow : Point → Point → List Point → Maybe (List Point)
    grow p q xs with C.and (W.marked p q xs) (exposed xs p q)
    ... | false = nothing
    ... | true = just (carrier p q xs xs)

-- Signed affine area. The two difference numerators have common sign
-- factor w(p)^2*w(q)*w(z); correct for either representative sign.
left : M.Point → M.Point → M.Point → Bool
left p q z = B.lt (pos 0) ((B.dx p q M.* B.dy p z M.- B.dy p q M.* B.dx p z) M.* M.Point.w q M.* M.Point.w z)
module G = Growth T.chart
module S = G.Rule left true
advance : Maybe (List M.Point) → Maybe (List M.Point)
advance nothing = nothing
advance (just xs) = S.grow M.p M.q xs
agree : Maybe (List M.Point) → List M.Point → Bool
agree nothing _ = false
agree (just xs) ys = C.and (M.all (M.contains xs) ys) (M.all (M.contains ys) xs)
seg = just (M.p ∷ M.q ∷ [])
pent = advance seg
top = advance pent
lower-exact : agree pent T.ps ≡ true
lower-exact = refl
upper-exact : agree top T.xs ≡ true
upper-exact = refl
stop : advance top ≡ nothing
stop = refl

-- Independent control: B.place reverses orientation and translates the
-- input. Reverse enumeration of the endpoints, but keep the directed mark.
module Moved = G.Rule left false
movedStep : Maybe (List M.Point) → Maybe (List M.Point)
movedStep nothing = nothing
movedStep (just xs) = Moved.grow B.p′ B.q′ xs
movedPent = movedStep (just (B.q′ ∷ B.p′ ∷ []))
movedTop = movedStep movedPent
moved-lower : agree movedPent (M.map B.place T.ps) ≡ true
moved-lower = refl
moved-upper : agree movedTop (M.map B.place M.expected) ≡ true
moved-upper = refl
moved-stop : movedStep movedTop ≡ nothing
moved-stop = refl
