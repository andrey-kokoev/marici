{-# OPTIONS --safe --cubical #-}
module PGALocalFixedContactLimit where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane)
import PGAInheritedRelation as I
import PGALocalCliqueWitness as CW

module Limit (π : Plane) where
  module K = CW.Cert π
  open K
  open Plane π using (Point)
  compose : ∀ {s t u} → Sub s t → Sub t u → Sub s u
  compose nil _ = nil
  compose (take g) (take h) = take (compose g h)
  compose (pass g) (take h) = pass (compose g h)
  compose g (pass h) = pass (compose g h)

  module Star (small large : I.Evidence) (e : A.W.Rel) (o a b c d : Point) where
    On : I.Evidence → Point → Point → Set
    On k x y = I.sameE (e x y) k ≡ true
    data Binary (x y : Point) : Set where
      s : On small x y → Binary x y
      l : On large x y → Binary x y
    star = o ∷ a ∷ b ∷ c ∷ d ∷ []
    data Fail (xs : List Point) : Set where
      three : A.clique 3 small e xs ≡ true → Fail xs
      four : A.clique 4 large e xs ≡ true → Fail xs
    limit : ∀ {xs} → Sub star xs → On small o a → On small o b → On small o c → On small o d →
      Binary a b → Binary a c → Binary a d → Binary b c → Binary b d → Binary c d → Fail xs
    limit {xs} sub oa ob oc od = go where
      hit : ∀ {x y} → Sub (o ∷ x ∷ y ∷ []) star → On small o x → On small o y → On small x y → Fail xs
      hit nodes ox oy xy = three (sound 3 (add (yes ox (yes oy end)) (add (yes xy end) (add end empty))) (compose nodes sub))
      go : Binary a b → Binary a c → Binary a d → Binary b c → Binary b d → Binary c d → Fail xs
      go (s h) _ _ _ _ _ = hit (take (take (take nil))) oa ob h
      go (l _) (s h) _ _ _ _ = hit (take (take (pass (take nil)))) oa oc h
      go (l _) (l _) (s h) _ _ _ = hit (take (take (pass (pass (take nil))))) oa od h
      go (l _) (l _) (l _) (s h) _ _ = hit (take (pass (take (take nil)))) ob oc h
      go (l _) (l _) (l _) (l _) (s h) _ = hit (take (pass (take (pass (take nil))))) ob od h
      go (l _) (l _) (l _) (l _) (l _) (s h) = hit (take (pass (pass (take (take nil))))) oc od h
      go (l ab) (l ac) (l ad) (l bc) (l bd) (l cd) = four (sound 4
        (add (yes ab (yes ac (yes ad end))) (add (yes bc (yes bd end)) (add (yes cd end) (add end empty))))
        (compose (pass (take (take (take (take nil))))) sub))
