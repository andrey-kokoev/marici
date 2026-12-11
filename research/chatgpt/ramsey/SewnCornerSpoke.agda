{-# OPTIONS --cubical --safe #-}
module SewnCornerSpoke where

import ConeHistoryEight as H
open import PentagonForwardMark using (Direction)
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality

-- Two retained boundaries and a pole, rather than a prescribed Fin size.
data Site : Set where
  pole : Site
  first second : H.Vertex → Site

not : Bool → Bool
not true = false
not false = true
_∨_ : Bool → Bool → Bool
true ∨ b = true
false ∨ b = b

-- Oriented seam: j is measured in the sector frame of i. This rule
-- is supplied, not inferred from the quotas.
seam : H.Vertex → H.Vertex → Bool
seam (H.c i) (H.c j) = H.eq i j ∨ H.eq (H.next j) i
seam (H.c i) (H.s j) = not (H.eq (H.next j) i)
seam (H.s i) (H.c j) = not (H.eq i j)
seam (H.s i) (H.s j) = H.eq (H.next i) j ∨ H.eq (H.next (H.next i)) j

spoke : H.Vertex → Bool
spoke (H.c _) = false
spoke (H.s _) = true
red : Site → Site → Bool
red pole pole = false
red pole (first x) = spoke x
red pole (second x) = spoke x
red (first x) pole = spoke x
red (second x) pole = spoke x
red (first x) (first y) = H.red x y
red (second x) (second y) = H.red x y
red (first x) (second y) = seam x y
red (second y) (first x) = seam x y

retain : ∀ x y → red (first x) (first y) ≡ H.red x y
retain x y = refl

-- The corner/spoke shape labels each pole bank, but the two copies
-- that preserve history are transverse to those banks.
redBank blueBank : H.Vertex → Site
redBank (H.c i) = first (H.s i)
redBank (H.s i) = second (H.s i)
blueBank (H.c i) = first (H.c i)
blueBank (H.s i) = second (H.c i)
redMember : ∀ x → red pole (redBank x) ≡ true
redMember (H.c i) = refl
redMember (H.s i) = refl
blueMember : ∀ x → red pole (blueBank x) ≡ false
blueMember (H.c i) = refl
blueMember (H.s i) = refl

prepend : {A B : Set} → (A → B) → List A → List B → List B
prepend f [] ys = ys
prepend f (x ∷ xs) ys = f x ∷ prepend f xs ys
sites = pole ∷ prepend first H.vertices (prepend second H.vertices [])

-- A tetrahedron occurs iff its earliest vertex sees a triangle in the
-- remaining list, or it lies entirely in that list.
module Check (edge : Site → Site → Bool) where
  contacts : Bool → Site → List Site → List Site
  contacts k x [] = []
  contacts k x (y ∷ ys) with k | edge x y
  ... | true | true = y ∷ contacts true x ys
  ... | false | false = y ∷ contacts false x ys
  ... | a | _ = contacts a x ys
  inhabited : List Site → Bool
  inhabited [] = false
  inhabited (_ ∷ _) = true
  liftClique : (List Site → Bool) → Bool → List Site → Bool
  liftClique p k [] = false
  liftClique p k (x ∷ xs) = p (contacts k x xs) ∨ liftClique p k xs
  tetra : Bool → List Site → Bool
  tetra k = liftClique (liftClique (liftClique inhabited k) k) k
open Check red public
redFree : tetra true sites ≡ false
redFree = refl
blueFree : tetra false sites ≡ false
blueFree = refl
