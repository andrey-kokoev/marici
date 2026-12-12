{-# OPTIONS --safe --cubical #-}
module PGAOffDiagonalDeduction where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; _==_)
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney using (Plane; module Walk)
import PGAObservedGrid as Audit
import PGAObserved34Step as Prior
import PGAFrameAscentCheck as Ref
import PGAInheritedRelation as I
import PGAPartnerClosure as K
import PGARootProjection as Root
import PGAClosedJourney as D
import PGAMarkedReflection as L
open import ReflectedPGACarrier using (and)

-- If a proposed color would complete a prohibited triangle or four,
-- add the opposite color. Never break ties or overwrite observations.
module Pass (triangleColor : Bool) (vs : List Nat) (t : K.Table) where
  module P = K.Pass vs t
  blocked : Bool → Nat → Nat → Bool
  blocked c x y with I.sameE (K.sign c) (K.sign triangleColor)
  ... | false = P.four c x y
  ... | true = K.any (λ z → and (P.has c x z) (P.has c y z)) vs
  update : Nat → Nat → I.Evidence
  update x y with K.at t x y | x == y
  ... | I.ev false false | false = I.ev (blocked false x y) (blocked true x y)
  ... | e | _ = e
  result = P.table update

module Edge (π : Plane) where
  module W = Walk π
  open Plane π
  open W.State
  module Build (p q r s a : Point) (e : W.Rel) where
    rest = r ∷ s ∷ a ∷ []
    module R = Root.Root same join mirror congruent parallel strip p q rest e
    -- Reflect in polygon hinges. The marked baseline is not a hinge.
    sites₈ = p ∷ q ∷ r ∷ s ∷ a ∷ mirror (join s a) r ∷ mirror (join q r) s ∷ mirror (join r s) p ∷ []
    raw = L.map (λ x → L.map (R.relation x) sites₈) sites₈
    vs = K.range 8
    closed = D.Iterate.go (Pass.result false vs) (D.zipEq (D.zipEq I.sameE)) 28 raw
    lifted = W.state (W.arc p q) sites₈ (W.deliver sites₈ R.relation closed)
  grow : W.State → Maybe W.State
  grow (W.state (W.arc p q) (i ∷ j ∷ r ∷ s ∷ a ∷ []) e) with and (same p i) (same q j)
  ... | true = just (Build.lifted p q r s a e)
  ... | false = nothing
  grow _ = nothing
  cut = Prior.Edge.cut π

module E = Edge Ref.chart
module T = Audit.Test Ref.chart
lifted = E.grow Prior.source
source-ok = Prior.source-ok
target-ok : T.check Audit.four Audit.three (Prior.unbox lifted) ≡ true
target-ok = refl
return-ok : E.cut (Prior.unbox lifted) ≡ just Prior.source
return-ok = refl
