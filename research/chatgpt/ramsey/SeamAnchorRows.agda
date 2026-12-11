{-# OPTIONS --cubical --safe #-}
module SeamAnchorRows where

import ConeHistoryEight as H
open import SewnCornerSpoke
open import SeamRotationFreedom using (rotate; all; same; phases)
open import PentagonForwardMark using (Direction; north; east; south; west)
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality

mirror : Direction → Direction
mirror north = north
mirror east = west
mirror south = south
mirror west = east
reflectV : H.Vertex → H.Vertex
reflectV (H.c d) = H.c (mirror d)
reflectV (H.s d) = H.s (mirror d)
orient : Bool → H.Vertex → H.Vertex
orient false x = x
orient true x = reflectV x

-- Simultaneous rotations cancel in the relative frame. One rotation
-- and two reflection flags suffice; neither copy has to be exchanged.
record Frame : Set where
  constructor frame′
  field left right : Bool
        shift : Direction
panel : Frame → H.Vertex → H.Vertex → Bool
panel (frame′ l r d) x y = seam (orient l x) (rotate d (orient r y))
frames = prepend (frame′ false false) phases (prepend (frame′ false true) phases
         (prepend (frame′ true false) phases (prepend (frame′ true true) phases [])))
rowSame : Frame → Frame → H.Vertex → Bool
rowSame a b x = all (λ y → same (panel a x y) (panel b x y)) H.vertices
both : Bool → Bool → Bool
both true b = b
both false b = false
anchorSame : Frame → Frame → Bool
anchorSame a b = both (rowSame a b (H.c north)) (rowSame a b (H.c east))
frameSame : Frame → Frame → Bool
frameSame (frame′ l r d) (frame′ l′ r′ d′) = both (same l l′) (both (same r r′) (H.eq d d′))
-- Agreement on these adjacent corner rows is exactly equality of frames.
anchorsSeparate : all (λ a → all (λ b → same (anchorSame a b) (frameSame a b)) frames) frames ≡ true
anchorsSeparate = refl

color : Frame → Site → Site → Bool
color f (first x) (second y) = panel f x y
color f (second y) (first x) = panel f x y
color f x y = red x y
allLegal : all (λ f → not (Check.tetra (color f) true sites ∨ Check.tetra (color f) false sites)) frames ≡ true
allLegal = refl
