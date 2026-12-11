{-# OPTIONS --cubical --safe #-}
module BaseEdgeFixedPlane where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Sigma
open import BaseEdgePlacement using (Empty)

-- Affine coordinates over F2. The shear matrix is [1 1; 0 1].
Plane = Σ Bool (λ _ → Bool)
flip : Bool → Bool
flip false = true
flip true = false
shear : Plane → Plane
shear (x , false) = x , false
shear (x , true) = flip x , true
involution : (p : Plane) → shear (shear p) ≡ p
involution (x , false) = refl
involution (false , true) = refl
involution (true , true) = refl
fixesOld : (x : Bool) → shear (x , false) ≡ (x , false)
fixesOld x = refl
noFixedLift : (x : Bool) → shear (x , true) ≡ (x , true) → Empty
noFixedLift false ()
noFixedLift true ()
