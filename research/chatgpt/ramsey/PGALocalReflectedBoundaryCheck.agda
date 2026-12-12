{-# OPTIONS --safe --cubical #-}
module PGALocalReflectedBoundaryCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
import Agda.Builtin.Nat
open import Agda.Builtin.Equality
open import PGALocalPathExecution using (Axis)
import PGALocalPathExecution as X
import PGAFrameAscentCheck as Ref
import PGAObservedGrid as Audit
import PGAMarkedReflection as M
import PGALocalReflectedBoundary as Fold
import PGALocalSignedMirrorCheck as T
import PGALocalTriangleSignCheck as Sign
import PGALocalGridNamedPeak as Named
import PGAInheritedRelation as I
open import ReflectedPGACarrier using (and)
module B = Fold.Boundary Ref.chart
module W = B.W

operand : Bool → Axis → Maybe W.State
operand a b = Sign.compare (B.opposite a) (T.parent b)
peak : Bool → Axis → Maybe W.State
peak a b with operand a b
... | nothing = nothing
... | just s = B.write a s
passes : ∀ a b → T.check Audit.four Audit.four (peak a b) ≡ true
passes true X.E = refl
passes true X.N = refl
passes false X.E = refl
passes false X.N = refl

-- Check every named contact on the newly executed relation, and check
-- that the read boundary traverses exactly the old points. No reference
-- peak, numeric label map or expected mask is used in these checks.
points : Bool → Maybe W.State → Bool
points a (just s@(W.state (W.arc r _) xs e)) with B.read a s | B.write a s
... | just ring | just t = and (T.A.all (W.G.has ring) xs) (and (T.A.all (W.G.has xs) ring)
  (and (T.A.graph e ring) (Named.rows ring ring (B.L.pole r ring) e (W.State.obs t))))
... | _ | _ = false
points _ _ = false
contacts : ∀ a b → points a (operand a b) ≡ true
contacts true X.E = refl
contacts true X.N = refl
contacts false X.E = refl
contacts false X.N = refl

-- The site/mark readback is on the unmodified comparison states.
decodeSites : Maybe W.State → Maybe (List M.Point)
decodeSites nothing = nothing
decodeSites (just s) = just (W.State.sites (B.pull s))
oldSites : Maybe W.State → Maybe (List M.Point)
oldSites nothing = nothing
oldSites (just s) = just (W.State.sites s)
siteExact : ∀ a b → decodeSites (peak a b) ≡ oldSites (operand a b)
siteExact true X.E = refl
siteExact true X.N = refl
siteExact false X.E = refl
siteExact false X.N = refl

-- Check full state equality on explicitly support-restricted inputs.
-- Do NOT silently equate these functions with the unrestricted comparison
-- functions. They agree on all retained pairs, not definitionally everywhere.
restrict : W.State → W.State
restrict (W.state m xs e) = W.state m xs (B.O.erase xs e)
blank : ∀ xs e → B.O.BlankOutside xs (B.O.erase xs e)
blank xs e u v with B.O.inside xs u v
... | true = λ ()
... | false = λ _ → refl
clean : Bool → Axis → Maybe W.State
clean a b with operand a b
... | just s = just (restrict s)
... | nothing = nothing
step : Bool → Maybe W.State → Maybe W.State
step a nothing = nothing
step a (just s) = B.write a s
back : Maybe W.State → Maybe W.State
back nothing = nothing
back (just s) = just (B.pull s)
cleanPass : ∀ a b → T.check Audit.four Audit.four (step a (clean a b)) ≡ true
cleanPass true X.E = refl
cleanPass true X.N = refl
cleanPass false X.E = refl
cleanPass false X.N = refl
liftJust : ∀ {s t : W.State} → s ≡ t → just s ≡ just t
liftJust refl = refl
cert : ∀ m r xs ring e → W.length (B.L.fresh r ring) ≡ Agda.Builtin.Nat.suc (W.length xs) →
  let obs = B.O.erase xs e in just (B.pull (W.state m (xs B.D.++ B.L.fresh r ring) (B.L.relation r xs ring obs))) ≡ just (W.state m xs obs)
cert m r xs ring e size = liftJust (B.exact m r xs ring _ size (blank xs e))
get : ∀ {A : Set} → A → Maybe A → A
get d nothing = d
get d (just x) = x
module Case (a : Bool) (b : Axis) where
  s = get W.start (operand a b)
  ring = get [] (B.read a (restrict s))
  checked = cert (W.State.mark s) M.p (W.State.sites s) ring (W.State.obs s)
cleanReturn : ∀ a b → back (step a (clean a b)) ≡ clean a b
cleanReturn true X.E = Case.checked true X.E refl
cleanReturn true X.N = Case.checked true X.N refl
cleanReturn false X.E = Case.checked false X.E refl
cleanReturn false X.N = Case.checked false X.N refl
