{-# OPTIONS --safe --cubical #-}
module PGALocalGridFirstPair where

open import Agda.Builtin.Nat using (suc)
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (one; two; three)
import PGALocalPathExecution as X
import PGALocalFirstPair as P
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGALocalTrace as T
import PGALocalCycleFold as CF
module D = CF.Fold Ref.chart
import PGALocalAntipode as AP
module L = AP.Lift Ref.chart
open import Agda.Builtin.Maybe using (Maybe; just; nothing)
open X using (Axis; E; N)
module F = X.Run Ref.chart M.p M.q
open F.G using (module W)
open W using (State; state; bare; arc; blank)

-- Closed vocabulary. Reuse the frame interpreter for site writes.
data Edit : Set where
  frame : F.G.Edit → Edit
  mark unmark bend trim spread narrow : Edit
  cap uncap rim unrim : Edit
  splitSides fuseSides : Edit
  colorSides clearSides unfoldFold cutFold colorFold clearFold : Axis → Edit
  liftSites dropSites liftColor dropColor : Axis → Edit
  ink wipe : Axis → Edit
-- Strip law: preserve old queries, extend the marked color to new
-- distinct pairs. Both directions read that color on the current mark.
open import PGAAbstractJourney using (Plane)
import PGALocalStripCheck as Strip
extendObs : M.Point → M.Point → M.Point → W.Rel → W.Rel
extendObs x y z e u v with W.G.has (x ∷ y ∷ []) u | W.G.has (x ∷ y ∷ []) v
... | true | true = e u v
... | _ | _ = Strip.L.observe (x ∷ y ∷ z ∷ []) (e x y) u v
-- Complete the handed cut square on the live marked segment. Traverse
-- its boundary in order: neighbors inherit the segment color; chords
-- have the other color. Neither operation takes a grid coordinate.
rimObs : M.Point → M.Point → List M.Point → W.Rel → W.Rel
rimObs x y rs e u v with W.G.has (x ∷ y ∷ []) u | W.G.has (x ∷ y ∷ []) v
... | true | true = e u v
... | _ | _ = W.cycle x y rs (e x y) u v
other : Axis → Axis
other E = N
other N = E
foldOrder : Axis → W.Rel → List M.Point → List M.Point
foldOrder a e = D.cycleOrder (P.forced (other a)) e
record Ring : Set where
  constructor ring
  field root : M.Point
        retainedSites order tail : List M.Point
        prior : W.Rel
open Ring
suffix : List M.Point → List M.Point → Maybe (List M.Point)
suffix [] xs = just xs
suffix (x ∷ xs) (y ∷ ys) with M.same x y
... | true = suffix xs ys
... | false = nothing
suffix _ [] = nothing
assemble : Axis → State → Maybe Ring
assemble a (state (arc p q) (x ∷ y ∷ z ∷ rs) e) with suffix (D.extra x y z) rs
... | just ts = just (ring x ((x ∷ y ∷ z ∷ []) D.++ D.extra x y z) ord ts (D.relation (x ∷ y ∷ z ∷ []) ord src (P.forced a))) where
  ord = D.triangleRing x y z
  src = extendObs x y z (P.pairWith (e x y) x y blank)
... | nothing = folded rs where
  folded : List M.Point → Maybe Ring
  folded (s ∷ t ∷ rest) = match (suffix row rest) where
    five = x ∷ y ∷ z ∷ s ∷ t ∷ []
    src = rimObs x y (z ∷ s ∷ t ∷ []) (P.pairWith (e x y) x y blank)
    walk = D.cycleOrder (P.forced a) src five
    row = D.row walk
    match : Maybe (List M.Point) → Maybe Ring
    match (just ts) with suffix (W.polygonRest true x y) (z ∷ s ∷ t ∷ [])
    ... | just [] = just (ring x (five D.++ row) (walk D.++ row) ts (D.relation five (walk D.++ row) src (P.forced a)))
    ... | _ = nothing
    match nothing = nothing
  folded _ = nothing
assemble _ _ = nothing
-- Require the live mark and observations on the reconstructed rim.
-- Geometry alone must not enable a lift on an unrelated operand.
view : Axis → State → Maybe Ring
view a st@(state (arc p q) (x ∷ y ∷ xs) e) with M.same p x | M.same q y | assemble a st
... | true | true | just r with order r | D.drop (D.half (W.length (order r))) (order r)
...   | i ∷ j ∷ _ | k ∷ _ with I.sameE (e i j) (P.forced a) | I.sameE (e i k) (P.forced a)
...     | true | true = just r
...     | _ | _ = nothing
view a st@(state (arc p q) (x ∷ y ∷ xs) e) | true | true | just r | _ | _ = nothing
view a st@(state (arc p q) (x ∷ y ∷ xs) e) | _ | _ | _ = nothing
view _ _ = nothing
bareRing dressedRing : Axis → State → Bool
bareRing a s with view a s
... | just (ring _ _ _ [] _) = true
... | _ = false
dressedRing a s with view a s
... | just r with suffix (L.fresh (root r) (order r)) (tail r)
...   | just [] = true
...   | _ = false
dressedRing a s | nothing = false
newSites : Axis → State → List M.Point
newSites a s with view a s
... | just r = L.fresh (root r) (order r)
... | nothing = []
edgeOf : List M.Point → W.Rel → I.Evidence
edgeOf (x ∷ y ∷ _) e = e x y
edgeOf _ _ = I.missing
template : Axis → W.Mark → List M.Point → I.Evidence → W.Rel
template a m xs c with assemble a (state m xs (λ _ _ → c))
... | just r = prior r
... | nothing = blank
extendColor parentColor : Axis → State → W.Rel
extendColor a s@(state m xs e) with view a s
... | just r = L.relation (root r) (retainedSites r) (order r) e
... | nothing = e
parentColor a (state m xs e) = template a m xs (edgeOf xs e)
run : Edit → State → State
run (liftSites a) s@(state m xs e) = state m (xs D.++ newSites a s) e
run (dropSites a) s@(state m xs e) = state m (L.cut xs) e
run (liftColor a) s@(state m xs e) = state m xs (extendColor a s)
run (dropColor a) s@(state m xs e) = state m xs (parentColor a s)
run splitSides (state m (x ∷ y ∷ z ∷ []) e) = state m (x ∷ y ∷ z ∷ D.extra x y z) e
run fuseSides (state m (x ∷ y ∷ z ∷ rs) e) = state m (x ∷ y ∷ z ∷ []) e
run (colorSides a) (state m xs@(x ∷ y ∷ z ∷ rs) e) = state m xs (D.relation (x ∷ y ∷ z ∷ []) (D.triangleRing x y z) e (P.forced a))
run (clearSides a) (state m xs@(x ∷ y ∷ z ∷ rs) e) = state m xs (extendObs x y z (P.pairWith (e x y) x y blank))
run (unfoldFold a) (state m xs e) = state m (xs D.++ D.row (foldOrder a e xs)) e
run (cutFold a) (state m (x ∷ y ∷ r ∷ s ∷ t ∷ rs) e) = state m (x ∷ y ∷ r ∷ s ∷ t ∷ []) e
run (colorFold a) (state m xs@(x ∷ y ∷ r ∷ s ∷ t ∷ rs) e) = state m xs (D.relation old (foldOrder a e old D.++ rs) e (P.forced (other a))) where
  old = x ∷ y ∷ r ∷ s ∷ t ∷ []
run (clearFold a) (state m xs@(x ∷ y ∷ r ∷ s ∷ t ∷ rs) e) = state m xs (rimObs x y (r ∷ s ∷ t ∷ []) (P.pairWith (e x y) x y blank))
run cap (state m (x ∷ y ∷ []) e) = state m (x ∷ y ∷ W.polygonRest true x y) e
run uncap (state m (x ∷ y ∷ rs) e) = state m (x ∷ y ∷ []) e
run rim (state m xs@(x ∷ y ∷ rs) e) = state m xs (rimObs x y rs e)
run unrim (state m xs@(x ∷ y ∷ rs) e) = state m xs (P.pairWith (e x y) x y blank)
run bend (state m (x ∷ y ∷ []) e) = state m (x ∷ y ∷ Plane.turn Ref.chart true y x ∷ []) e
run trim (state m (x ∷ y ∷ z ∷ []) e) = state m (x ∷ y ∷ []) e
run spread (state m xs@(x ∷ y ∷ z ∷ []) e) = state m xs (extendObs x y z e)
run narrow (state m xs@(x ∷ y ∷ z ∷ []) e) = state m xs (P.pairWith (e x y) x y blank)
run (frame a) = F.G.run a
run mark (state bare xs@(x ∷ y ∷ []) e) = state (arc x y) xs e
run unmark (state (arc _ _) xs e) = state bare xs e
run (ink a) (state m@(arc _ _) xs@(x ∷ y ∷ []) e) = state m xs (P.observePair a x y e)
run (wipe a) (state m xs e) = state m xs blank
run _ s = s
inv : Edit → Edit
inv (frame a) = frame (F.G.inv a)
inv splitSides = fuseSides
inv fuseSides = splitSides
inv (colorSides a) = clearSides a
inv (clearSides a) = colorSides a
inv (unfoldFold a) = cutFold a
inv (cutFold a) = unfoldFold a
inv (colorFold a) = clearFold a
inv (clearFold a) = colorFold a
inv (liftSites a) = dropSites a
inv (dropSites a) = liftSites a
inv (liftColor a) = dropColor a
inv (dropColor a) = liftColor a
inv cap = uncap
inv uncap = cap
inv rim = unrim
inv unrim = rim
inv bend = trim
inv trim = bend
inv spread = narrow
inv narrow = spread
inv mark = unmark
inv unmark = mark
inv (ink a) = wipe a
inv (wipe a) = ink a
parent = state bare (M.p ∷ []) blank
pair = M.p ∷ M.q ∷ []
s₁ = state bare pair blank
s₂ = state (arc M.p M.q) pair blank
-- A spread is reversible only for a canonical old pair relation.
coated : M.Point → M.Point → M.Point → I.Evidence → State
coated x y z c = state (arc x y) (x ∷ y ∷ z ∷ []) (P.pairWith c x y blank)
readsColor : M.Point → M.Point → M.Point → I.Evidence → Set
readsColor x y z c = W.State.obs (run spread (coated x y z c)) x y ≡ c
recover : ∀ {x y z c} → readsColor x y z c → run narrow (run spread (coated x y z c)) ≡ coated x y z c
recover {x} {y} {z} {c} eq rewrite eq = refl
panel : M.Point → M.Point → I.Evidence → State
panel x y c = state (arc x y) (x ∷ y ∷ W.polygonRest true x y) (P.pairWith c x y blank)
rimColor : M.Point → M.Point → I.Evidence → Set
rimColor x y c = W.State.obs (run rim (panel x y c)) x y ≡ c
uncolor : ∀ {x y c} → rimColor x y c → run unrim (run rim (panel x y c)) ≡ panel x y c
uncolor eq rewrite eq = refl
foldBase : M.Point → M.Point → I.Evidence → State
foldBase x y c = run rim (panel x y c)
foldBare : Axis → M.Point → M.Point → I.Evidence → State
foldBare a x y c = run (unfoldFold a) (foldBase x y c)
foldRead : Axis → M.Point → M.Point → I.Evidence → Set
foldRead a x y c = W.State.obs (run (colorFold a) (foldBare a x y c)) x y ≡ c
foldRecover : ∀ {a x y c} → foldRead a x y c → run (clearFold a) (run (colorFold a) (foldBare a x y c)) ≡ foldBare a x y c
foldRecover eq rewrite eq = refl
triBase : M.Point → M.Point → M.Point → I.Evidence → State
triBase x y z c = run spread (coated x y z c)
triRead : Axis → M.Point → M.Point → M.Point → I.Evidence → Set
triRead a x y z c = W.State.obs (run (colorSides a) (run splitSides (triBase x y z c))) x y ≡ c
triRecover : ∀ {a x y z c} → triRead a x y z c → run (clearSides a) (run (colorSides a) (run splitSides (triBase x y z c))) ≡ run splitSides (triBase x y z c)
triRecover eq rewrite eq = refl
rowSize : Axis → State → Set
rowSize a s = W.length (newSites a s) ≡ suc (W.length (W.State.sites s))
siteRecover : ∀ {a s} → rowSize a s → run (dropSites a) (run (liftSites a) s) ≡ s
siteRecover {a} {s@(state m xs e)} sz rewrite L.cut++ xs (newSites a s) sz = refl
canonical keepsEdge : Axis → State → Set
canonical a s = parentColor a s ≡ W.State.obs s
keepsEdge a s = edgeOf (W.State.sites s) (extendColor a s) ≡ edgeOf (W.State.sites s) (W.State.obs s)
colorRecover : ∀ {a s} → canonical a s → keepsEdge a s → run (dropColor a) (run (liftColor a) s) ≡ s
colorRecover {a} {state m xs e} canon kept rewrite kept | canon = refl
data Enabled : Edit → State → Set where
  ls+ : ∀ {s} a → bareRing a s ≡ true → rowSize a s → Enabled (liftSites a) s
  ls- : ∀ {s} a → bareRing a s ≡ true → rowSize a s → Enabled (dropSites a) (run (liftSites a) s)
  lc+ : ∀ {s} a → dressedRing a s ≡ true → canonical a s → keepsEdge a s → Enabled (liftColor a) s
  lc- : ∀ {s} a → dressedRing a s ≡ true → canonical a s → keepsEdge a s → Enabled (dropColor a) (run (liftColor a) s)
  side+ : ∀ {x y z e} → Enabled splitSides (state (arc x y) (x ∷ y ∷ z ∷ []) e)
  side- : ∀ {x y z e} → Enabled fuseSides (run splitSides (state (arc x y) (x ∷ y ∷ z ∷ []) e))
  sc+ : ∀ {x y z c} a → triRead a x y z c → Enabled (colorSides a) (run splitSides (triBase x y z c))
  sc- : ∀ {x y z c} a → triRead a x y z c → Enabled (clearSides a) (run (colorSides a) (run splitSides (triBase x y z c)))
  fo+ : ∀ {x y c} a → Enabled (unfoldFold a) (foldBase x y c)
  fo- : ∀ {x y c} a → Enabled (cutFold a) (foldBare a x y c)
  fc+ : ∀ {x y c} a → foldRead a x y c → Enabled (colorFold a) (foldBare a x y c)
  fc- : ∀ {x y c} a → foldRead a x y c → Enabled (clearFold a) (run (colorFold a) (foldBare a x y c))
  capOK : ∀ {x y e} → Enabled cap (state (arc x y) (x ∷ y ∷ []) e)
  uncapOK : ∀ {x y e} → Enabled uncap (run cap (state (arc x y) (x ∷ y ∷ []) e))
  rimOK : ∀ {x y c} → rimColor x y c → Enabled rim (panel x y c)
  unrimOK : ∀ {x y c} → rimColor x y c → Enabled unrim (run rim (panel x y c))
  bendOK : ∀ {m x y e} → Enabled bend (state m (x ∷ y ∷ []) e)
  trimOK : ∀ {m x y e} → Enabled trim (run bend (state m (x ∷ y ∷ []) e))
  spreadOK : ∀ {x y z c} → readsColor x y z c → Enabled spread (coated x y z c)
  narrowOK : ∀ {x y z c} → readsColor x y z c → Enabled narrow (run spread (coated x y z c))
  site : ∀ {a s} → F.G.Enabled a s → Enabled (frame a) s
  m+ : ∀ {x y e} → Enabled mark (state bare (x ∷ y ∷ []) e)
  m- : ∀ {x y e} → Enabled unmark (state (arc x y) (x ∷ y ∷ []) e)
  c+ : ∀ {x y} a → Enabled (ink a) (state (arc x y) (x ∷ y ∷ []) blank)
  c- : ∀ {x y} a → Enabled (wipe a) (run (ink a) (state (arc x y) (x ∷ y ∷ []) blank))
b+ : ∀ a → Enabled bend (run (ink a) s₂)
b+ a = bendOK
s+ : ∀ a → Enabled spread (run bend (run (ink a) s₂))
s+ a = spreadOK {c = P.forced a} refl
back : ∀ {a s} → Enabled a s → Enabled (inv a) (run a s)
back (site p) = site (F.G.back p)
back (ls+ a shape eq) = ls- a shape eq
back (ls- {s} a shape sz) rewrite siteRecover {a} {s} sz = ls+ a shape sz
back (lc+ a shape c k) = lc- a shape c k
back (lc- {s} a shape c k) rewrite colorRecover {a} {s} c k = lc+ a shape c k
back side+ = side-
back side- = side+
back (sc+ {c = c} a eq) = sc- {c = c} a eq
back (sc- {x} {y} {z} {c} a eq) rewrite triRecover {a} {x} {y} {z} {c} eq = sc+ {c = c} a eq
back (fo+ {c = c} a) = fo- {c = c} a
back (fo- {c = c} a) = fo+ {c = c} a
back (fc+ {c = c} a eq) = fc- {c = c} a eq
back (fc- {x} {y} {c} a eq) rewrite foldRecover {a} {x} {y} {c} eq = fc+ {c = c} a eq
back capOK = uncapOK
back uncapOK = capOK
back (rimOK {c = c} eq) = unrimOK {c = c} eq
back (unrimOK {x} {y} {c} eq) rewrite uncolor {x} {y} {c} eq = rimOK {c = c} eq
back bendOK = trimOK
back trimOK = bendOK
back (spreadOK {c = c} eq) = narrowOK {c = c} eq
back (narrowOK {x} {y} {z} {c} eq) rewrite recover {x} {y} {z} {c} eq = spreadOK {c = c} eq
back m+ = m-
back m- = m+
back (c+ a) = c- a
back (c- a) = c+ a
undo : ∀ {a s} → Enabled a s → run (inv a) (run a s) ≡ s
undo (site p) = F.G.undo p
undo (ls+ {s} a shape sz) = siteRecover {a} {s} sz
undo (ls- {s} a shape sz) = liftSite (siteRecover {a} {s} sz) where
  liftSite : ∀ {u v} → u ≡ v → run (liftSites a) u ≡ run (liftSites a) v
  liftSite refl = refl
undo (lc+ {s} a shape c k) = colorRecover {a} {s} c k
undo (lc- {s} a shape c k) = liftObs (colorRecover {a} {s} c k) where
  liftObs : ∀ {u v} → u ≡ v → run (liftColor a) u ≡ run (liftColor a) v
  liftObs refl = refl
undo side+ = refl
undo side- = refl
undo (sc+ {x} {y} {z} {c} a eq) = triRecover {a} {x} {y} {z} {c} eq
undo (sc- {x} {y} {z} {c} a eq) = lift (triRecover {a} {x} {y} {z} {c} eq) where
  lift : ∀ {s t} → s ≡ t → run (colorSides a) s ≡ run (colorSides a) t
  lift refl = refl
undo (fo+ a) = refl
undo (fo- a) = refl
undo (fc+ {x} {y} {c} a eq) = foldRecover {a} {x} {y} {c} eq
undo (fc- {x} {y} {c} a eq) = lift (foldRecover {a} {x} {y} {c} eq) where
  lift : ∀ {s t} → s ≡ t → run (colorFold a) s ≡ run (colorFold a) t
  lift refl = refl
undo capOK = refl
undo uncapOK = refl
undo (rimOK {x} {y} {c} eq) = uncolor {x} {y} {c} eq
undo (unrimOK {x} {y} {c} eq) = liftRim (uncolor {x} {y} {c} eq) where
  liftRim : ∀ {s t} → s ≡ t → run rim s ≡ run rim t
  liftRim refl = refl
undo bendOK = refl
undo trimOK = refl
undo (spreadOK {x} {y} {z} {c} eq) = recover {x} {y} {z} {c} eq
undo (narrowOK {x} {y} {z} {c} eq) = mapSpread (recover {x} {y} {z} {c} eq) where
  mapSpread : ∀ {s t} → s ≡ t → run spread s ≡ run spread t
  mapSpread refl = refl
undo m+ = refl
undo m- = refl
undo (c+ a) = refl
undo (c- a) = refl
module R = X.Executor Ref.chart run inv Enabled back undo
module K = T.Kernel run inv Enabled back undo
birth cutPair : Axis → K.Program
birth a = frame F.G.extend ∷ mark ∷ ink a ∷ []
cutPair a = wipe a ∷ unmark ∷ frame F.G.retract ∷ []
-- On entering from an empty boundary, the advanced bound is now two:
-- its pair color is forbidden. Each unit of the opposite bound permits
-- one more site of the forced color.
grow cut : R.Scripts
grow _ (state bare [] _) = frame F.G.seed ∷ []
grow a (state bare (_ ∷ []) _) = birth a
grow a (state (arc p q) (_ ∷ _ ∷ []) e) with I.sameE (e p q) (P.forced a)
... | true = bend ∷ spread ∷ []
... | false = []
grow _ _ = []
cut _ (state bare (_ ∷ []) _) = frame F.G.unseed ∷ []
cut a (state (arc p q) (_ ∷ _ ∷ []) e) with I.sameE (e p q) (P.forced a)
... | true = cutPair a
... | false = []
cut a (state (arc p q) (_ ∷ _ ∷ _ ∷ []) e) with I.sameE (e p q) (P.forced a)
... | true = narrow ∷ trim ∷ []
... | false = []
cut _ _ = []
sameList : List M.Point → List M.Point → Bool
sameList [] [] = true
sameList (x ∷ xs) (y ∷ ys) with M.same x y
... | true = sameList xs ys
... | false = false
sameList _ _ = false
-- Recognize the generated marked support and its observations. Length
-- alone cannot enable either subdivision or unfolding.
allSites : (M.Point → Bool) → List M.Point → Bool
allSites f [] = true
allSites f (x ∷ xs) with f x
... | true = allSites f xs
... | false = false
matchesOn : List M.Point → W.Rel → W.Rel → Bool
matchesOn xs e d = allSites (λ x → allSites (λ y → I.sameE (e x y) (d x y)) xs) xs
panelInput : M.Point → M.Point → List M.Point → W.Rel → Bool
panelInput p q xs e with sameList xs (p ∷ q ∷ W.polygonRest true p q) | I.sameE (e p q) I.yes | I.sameE (e p q) I.no
... | true | true | _ = matchesOn xs e (W.cycle p q (W.polygonRest true p q) I.yes)
... | true | _ | true = matchesOn xs e (W.cycle p q (W.polygonRest true p q) I.no)
... | _ | _ | _ = false
sideInput : Axis → M.Point → M.Point → List M.Point → W.Rel → Bool
sideInput a p q xs e with sameList xs (p ∷ q ∷ Plane.turn Ref.chart true q p ∷ [])
... | true = matchesOn xs e (Strip.L.observe xs (P.forced (other a)))
... | false = false
smallPlan : Axis → State → R.Plan
smallPlan a (state bare [] _) = R.repeatLive (grow (other a))
smallPlan a s@(state (arc p q) (x ∷ y ∷ []) e) with I.sameE (e p q) (P.forced (other a))
... | true = R.onceOnly (cap ∷ rim ∷ [])
... | false = R.onceOnly (grow a s)
smallPlan a s = R.onceOnly (grow a s)
forward₀ reverse₀ : R.Plans
forward₀ a s@(state (arc p q) xs e) with panelInput p q xs e | sideInput a p q xs e
... | true | _ = R.onceOnly (unfoldFold a ∷ colorFold a ∷ [])
... | _ | true = R.onceOnly (splitSides ∷ colorSides a ∷ [])
... | _ | _ = smallPlan a s
forward₀ a s = smallPlan a s
reverse₀ a (state (arc p q) (x ∷ y ∷ r ∷ s ∷ t ∷ v ∷ vs) e) with sameList (s ∷ t ∷ v ∷ vs) (D.extra x y r) | I.sameE (e x y) (P.forced (other a)) | sameList (r ∷ s ∷ t ∷ []) (W.polygonRest true p q) | sameList (v ∷ vs) (D.row (foldOrder a e (x ∷ y ∷ r ∷ s ∷ t ∷ [])))
... | true | true | _ | _ = R.onceOnly (clearSides a ∷ fuseSides ∷ [])
... | _ | _ | true | true = R.onceOnly (clearFold a ∷ cutFold a ∷ [])
... | _ | _ | _ | _ = R.onceOnly []
reverse₀ a (state (arc p q) (x ∷ y ∷ r ∷ t ∷ u ∷ []) e) with W.polygonRest true x y
... | v ∷ w ∷ z ∷ [] with M.same r v | M.same t w | M.same u z | I.sameE (e p q) (P.forced (other a))
...   | true | true | true | true = R.onceOnly (unrim ∷ uncap ∷ [])
...   | _ | _ | _ | _ = R.onceOnly []
reverse₀ a (state (arc p q) (x ∷ y ∷ r ∷ t ∷ u ∷ []) e) | _ = R.onceOnly []
reverse₀ a s@(state (arc p q) _ e) with I.sameE (e p q) (P.forced (other a))
... | true = R.repeatLive (cut (other a))
... | false = R.onceOnly (cut a s)
reverse₀ a s = R.onceOnly (cut a s)
forward reverse : R.Plans
forward a s with bareRing a s
... | true = R.onceOnly (liftSites a ∷ liftColor a ∷ [])
... | false = forward₀ a s
reverse a s with dressedRing a s
... | true = R.onceOnly (dropColor a ∷ dropSites a ∷ [])
... | false = reverse₀ a s
module Grid = R.WithPlans forward reverse
open Grid
incoming : (p : Path 1 1) → up p W.start ≡ parent
incoming (east (north start)) = refl
incoming (north (east start)) = refl

eastPair : Accepted 1 E parent three two
northPair : Accepted 1 N parent two three
Accepted.trace eastPair = K.step (site F.G.single) (K.step m+ (K.step (c+ E) K.end))
Accepted.retained eastPair = R.keep R.nil
Accepted.colors eastPair x y hx hy rewrite hx | hy = refl
Accepted.audit eastPair = refl
Accepted.trace northPair = K.step (site F.G.single) (K.step m+ (K.step (c+ N) K.end))
Accepted.retained northPair = R.keep R.nil
Accepted.colors northPair x y hx hy rewrite hx | hy = refl
Accepted.audit northPair = refl
arriveE : (p : Path 1 1) → Accepted 1 E (up p W.start) three two
arriveE p rewrite incoming p = eastPair
arriveN : (p : Path 1 1) → Accepted 1 N (up p W.start) two three
arriveN p rewrite incoming p = northPair
returnE : (p : Path 1 1) → apply 1 reverse E (up (east p) W.start) ≡ up p W.start
returnE p = K.exact (Accepted.trace (arriveE p))
returnN : (p : Path 1 1) → apply 1 reverse N (up (north p) W.start) ≡ up p W.start
returnN p = K.exact (Accepted.trace (arriveN p))
