{-# OPTIONS --cubical --safe #-}
module RetainedEdgeJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import BlindMarkedJourney as J
import FreeSingletonBirth as Z
import OpenedBoundaryBank as O
import FirstMarkedBirth as F
import TipBankContinuation as T
import SharedBoundaryFill as U
import MarkedBirthRoundTrip as R
open import PairSeedReplay using (arm; old)
open import PairForwardSeed using (and; or)
open import SewnCornerSpoke using (not)
open J using (Graph; graph; arc; bare; Move; to; stop; invalid)

-- Retain the birth edge itself, not a new pivot mark. Of the two banks
-- exactly one gives the two distinct images their active edge color.
module Output {X : Set} (rest : List X) where
  module G = O.Prepare rest
  c = O.corner (O.here {xs = rest})
  s = O.spoke (O.here {xs = rest})
  mark : J.Mark _
  mark with G.bank c s
  ... | true = arc (arm c) (arm s)
  ... | false = arc (old c) (old s)
  result = graph _ (F.liftEq G.same) G.Walk.Output.edge (F.liftSites G.sites) mark

module Step {X : Set} (eq r : X → X → Bool) (vs : List X) (a b : X) where
  module L = J.Live eq r vs a b
  module G = L.G
  liftMark = Output.mark G.O.rest
  up : Move
  up with and (O.finished G.O.opened) (and L.covers (L.unique L.path))
  ... | true = to (Output.result G.O.rest)
  ... | false = J.noGrowth (J.View.V.closed (graph X eq r vs (arc a b)) a b)

  -- Support of the retained arc: its ends plus the neighbors of its
  -- fork pivots. No choice of a pivot, bank size or target stage.
  module Outside = L.Read.Outside
  pivots = T.filter (Outside.fork a) L.Read.headBank
  some : List X → (X → Bool) → Bool
  some xs p = not (O.every xs (λ x → not (p x)))
  support = T.filter (λ x → or (eq a x) (or (eq b x) (some pivots (r x)))) vs
  module Bank = U.Fill eq r (O.every support) (λ x → x)
  -- Start with the retained arc. Follow the unique non-fork edge
  -- until a chord returns to the root, or the path has no successor.
  walk : List X → X → X → O.WalkResult X
  walk [] p x = O.exhausted
  walk (_ ∷ fuel) p x with Bank.fork a x
  ... | true = O.done (x ∷ [])
  ... | false with T.filter (λ y → and (not (or (eq y a) (eq y p))) (and (r x y) (not (Bank.fork x y)))) support
  ...   | [] = O.done (x ∷ [])
  ...   | y ∷ [] = O.prepend x (walk fuel x y)
  ...   | _ = O.branch
  -- The fresh tip has no outward link at the pair birth.
  -- Mark names can be outside the live list. Start the restriction at
  -- the selected sites; do not promote an external name to a site.
  fromSites : X → X → O.WalkResult X
  fromSites root tip with some vs (λ x → and (not (eq root x)) (r tip x))
  ... | true = O.prepend root (walk vs root tip)
  ... | false = O.done (root ∷ [])
  read : O.WalkResult X
  read with T.filter (eq a) vs | T.filter (eq b) vs
  ... | root ∷ [] | tip ∷ [] = fromSites root tip
  ... | _ | _ = O.branch
  down : Move
  down with read
  ... | O.done (x ∷ y ∷ zs) = L.restrict (x ∷ y ∷ zs) (arc x y)
  ... | O.done (x ∷ []) = L.restrict (x ∷ []) bare
  ... | _ = invalid

-- Unmarked states have only the two initial birth operations.
up rawDown : Graph → Move
up g@(graph _ _ _ _ bare) = J.forward g
up g@(graph _ e r vs (arc a b)) with J.View.valid g
... | true = Step.up e r vs a b
... | false = invalid
rawDown (graph _ e _ vs bare) = J.bareDown e vs
rawDown (graph _ e r vs (arc a b)) = Step.down e r vs a b

validate : Graph → Move → Move
validate g stop = stop
validate g invalid = invalid
validate g (to h) with up h
... | to k with J.match g k
...   | true = to h
...   | false = invalid
validate g (to h) | _ = invalid
accept : Graph → Move → Move
accept g m with J.View.valid g
... | true = validate g m
... | false = invalid
down : Graph → Move
down g = accept g (rawDown g)

-- A maximal run. Each edge must be the computed move; the final graph
-- must stop. A certificate cannot choose a different move or stop early.
data Run (f : Graph → Move) : Graph → Graph → Set₁ where
  halt : ∀ {g} → f g ≡ stop → Run f g g
  next : ∀ {g h t} → f g ≡ to h → Run f h t → Run f g t

peak = graph J.Ref.V (F.liftEq J.Ref.B.same) J.Ref.edge J.Ref.sites (arc J.root J.tip)
pent = J.sub R.expected (arc J.root J.tip)
pair = J.sub (J.root ∷ J.tip ∷ []) (arc J.root J.tip)
one = J.sub (J.root ∷ []) bare
birthPair = J.Birth.start (λ _ _ → true) Z.born
birthPent = graph _ (F.liftEq J.Ref.A.same) J.Ref.edgeA (F.liftSites J.Ref.A.sites) (arc J.Ref.root′ J.Ref.tip′)
ap : ∀ {ℓ l} {A : Set ℓ} {B : Set l} {x y : A} (f : A → B) → x ≡ y → f x ≡ f y
ap f refl = refl
join : ∀ {ℓ} {A : Set ℓ} {x y z : A} → x ≡ y → y ≡ z → x ≡ z
join refl q = q
abstract
  rawPeak : rawDown peak ≡ to pent
  rawPeak = refl
  cutPeak : down peak ≡ to pent
  cutPeak = join (ap (accept peak) rawPeak) refl
  cutPent : down pent ≡ to pair
  cutPent = refl
  cutPair : down pair ≡ to one
  cutPair = refl
  ascend : Run up J.origin peak
  ascend = next {h = J.single} refl (next {h = birthPair} refl
    (next {h = birthPent} refl (next {h = peak} refl (halt refl))))
  descend : Run down peak J.origin
  descend = next cutPeak (next cutPent (next cutPair (next {h = J.origin} refl (halt refl))))

data Legs : Graph → List (Graph → Move) → Graph → Set₁ where
  end : ∀ {s} → Legs s [] s
  then : ∀ {s t u f fs} → Run f s t → Legs t fs u → Legs s (f ∷ fs) u

twice : Legs J.origin (up ∷ down ∷ up ∷ down ∷ []) J.origin
twice = then ascend (then descend (then ascend (then descend end)))
