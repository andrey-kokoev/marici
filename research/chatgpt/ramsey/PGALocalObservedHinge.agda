{-# OPTIONS --safe --cubical #-}
module PGALocalObservedHinge where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I
import PGALocalSignedMirror as Signed

module Law (π : Plane) where
  module C = Signed.Cover π
  open Plane π
  module W = Walk π
  axis hingeColor : Bool → I.Evidence
  axis true = I.yes
  axis false = I.no
  hingeColor true = I.no
  hingeColor false = I.yes
  first : Bool → W.Rel → Point → List Point → Maybe Point
  first _ _ _ [] = nothing
  first a e r (x ∷ xs) with same r x | I.sameE (e r x) (hingeColor a)
  ... | false | true = just x
  ... | _ | _ = first a e r xs
  push pull : Bool → W.State → Maybe W.State
  push a (W.state m@(W.arc r _) xs e) with first a e r xs
  ... | nothing = nothing
  ... | just h = just (W.state m (C._++_ xs (H.copies xs xs)) (H.paint (axis a) xs e)) where
    module H = C.Along r h
  push a _ = nothing
  pull a (W.state m@(W.arc r _) xs e) with first a e r xs
  ... | nothing = nothing
  ... | just h = just (W.state m kept (C.O.erase kept e)) where
    kept = C.Along.keep r h [] xs
  pull a _ = nothing

  -- No image suffix can change a successful first read, if observations
  -- agree at the old entries. This uses no finiteness or size cutoff.
  data Agrees (f g : Point → I.Evidence) : List Point → Set where
    end : Agrees f g []
    step : ∀ {x xs} → f x ≡ g x → Agrees f g xs → Agrees f g (x ∷ xs)
  stable : ∀ a e d r xs ys h → Agrees (e r) (d r) xs → first a e r xs ≡ just h → first a d r (C._++_ xs ys) ≡ just h
  stable a e d r [] ys h end ()
  stable a e d r (x ∷ xs) ys h (step eq rest) rewrite eq with same r x | I.sameE (d r x) (hingeColor a)
  ... | false | true = λ ok → ok
  ... | true | _ = stable a e d r xs ys h rest
  ... | false | false = stable a e d r xs ys h rest
