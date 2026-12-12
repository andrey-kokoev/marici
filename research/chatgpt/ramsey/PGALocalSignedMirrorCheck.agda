{-# OPTIONS --safe --cubical #-}
module PGALocalSignedMirrorCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney using (Plane)
import PGALocalSignedMirror as Cover
import PGALocalVoronoiRowCheck as V
import PGAObservedGrid as Audit
import PGAFrameAscentCheck as Ref
import PGAInheritedRelation as I
import PGAMarkedReflection as M
open import PGALocalGridFirstPair using (run; ink; s₂; pair)
open import PGALocalPathExecution using (Axis; E; N)
module C = Cover.Cover Ref.chart
module W = C.W
module A = Audit.Test Ref.chart
module S = C.Along M.p M.q
module R = V.R

five = M.p ∷ R.samples false M.p M.q []
parent : Axis → W.State
parent E = W.state (W.arc M.p M.q) five (R.paint true pair five (W.State.obs (run (ink E) s₂)))
parent N = W.state (W.arc M.p M.q) five (R.paint false pair five (W.State.obs (run (ink N) s₂)))
actualE : R.push false (run (ink E) s₂) ≡ just (parent E)
actualE = refl
actualN : R.push true (run (ink N) s₂) ≡ just (parent N)
actualN = refl
check : Audit.Level → Audit.Level → Maybe W.State → Bool
check i j nothing = false
check i j (just s) = A.check i j s
oppositeE : check Audit.four Audit.three (C.push true (parent N)) ≡ true
oppositeE = refl
oppositeN : check Audit.three Audit.four (C.push false (parent E)) ≡ true
oppositeN = refl
sameE : check Audit.four Audit.three (C.push true (parent E)) ≡ false
sameE = refl
sameN : check Audit.three Audit.four (C.push false (parent N)) ≡ false
sameN = refl

-- A concrete failed query family, not just the audit Boolean. The fixed
-- frame origin, the old row midpoint and the reflected far row endpoint
-- form a monochromatic triangle when the marked and axis colors agree.
triangle : Bool → W.State → Bool
triangle a s with C.push a s
... | nothing = false
... | just t = A.clique 3 (ifOpp a) (W.State.obs t) named where
  ifOpp : Bool → I.Evidence
  ifOpp true = I.no
  ifOpp false = I.yes
  named = M.p ∷ R.offset false (Plane.midpoint Ref.chart M.p M.q) ∷ S.mir (R.offset false M.q) ∷ []
triE : triangle true (parent E) ≡ true
triE = refl
triN : triangle false (parent N) ≡ true
triN = refl

-- The fixed frame pair occurs in the retained list. This comparison
-- also works on different projective representatives of the old sites.
subPair : ∀ x → W.G.has pair x ≡ true → W.G.has five x ≡ true
subPair x with M.same M.p x | M.same M.q x | M.same (R.offset false M.p) x | M.same (R.offset false (Plane.midpoint Ref.chart M.p M.q)) x | M.same (R.offset false M.q) x
... | true | _ | _ | _ | _ = λ _ → refl
... | false | false | _ | _ | _ = λ ()
... | false | true | true | _ | _ = λ _ → refl
... | false | true | false | true | _ = λ _ → refl
... | false | true | false | false | true = λ _ → refl
... | false | true | false | false | false = λ _ → refl

absurd : ∀ {X : Set} → true ≡ false → X
absurd ()
insideBoth : ∀ xs u v → W.G.has xs u ≡ true → W.G.has xs v ≡ true → C.O.inside xs u v ≡ true
insideBoth xs u v hu hv rewrite hu = hv
trans : ∀ {X : Set} {x y z : X} → x ≡ y → y ≡ z → x ≡ z
trans refl eq = eq
sym : ∀ {X : Set} {x y : X} → x ≡ y → y ≡ x
sym refl = refl
blank5 : ∀ c e → C.O.BlankOutside five (R.paint c pair five e)
blank5 c e u v with W.G.has pair u in hu | W.G.has pair v in hv
... | true | true = λ out → absurd (trans (sym (insideBoth five u v (subPair u hu) (subPair v hv))) out)
... | true | false with W.G.has five u
...   | false = λ _ → refl
...   | true with W.G.has five v
...     | false = λ _ → refl
...     | true = λ ()
blank5 c e u v | false | hv with W.G.has five u
... | false = λ _ → refl
... | true with W.G.has five v
...   | false = λ _ → refl
...   | true = λ ()

kept : ∀ c xs e → C.O.Keeps xs e (S.paint c xs e)
kept c xs e u v with W.G.has xs u
... | false = λ ()
... | true with W.G.has xs v
...   | false = λ ()
...   | true = λ _ → refl
blankParent : ∀ b → C.O.BlankOutside five (W.State.obs (parent b))
blankParent E = blank5 true _
blankParent N = blank5 false _
restored : ∀ a b → C.O.erase five (S.paint a five (W.State.obs (parent b))) ≡ W.State.obs (parent b)
restored a b = C.O.restore five _ _ (blankParent b) (kept a five _)
back : Maybe W.State → Maybe W.State
back nothing = nothing
back (just t) = C.pull t
cutE : ∀ b → back (C.push true (parent b)) ≡ just (parent b)
cutE E rewrite restored I.yes E = refl
cutE N rewrite restored I.yes N = refl
cutN : ∀ b → back (C.push false (parent b)) ≡ just (parent b)
cutN E rewrite restored I.no E = refl
cutN N rewrite restored I.no N = refl
