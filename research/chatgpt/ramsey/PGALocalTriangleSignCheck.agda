{-# OPTIONS --safe --cubical #-}
module PGALocalTriangleSignCheck where

-- Proof-side comparison. No executor imports this module.
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Nat using (Nat)
import PGALocalTriangleSign as Sign
import PGALocalHingePeakSignature as Sig
import PGALocalObservedHingeCheck as Check
import PGALocalSignedMirrorCheck as T
import PGALocalGridFirstPair as G
import PGALocalGridEndpointCheck as Top
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGAObservedGrid as Audit
open import PGALocalPathExecution using (Axis; E; N)
module H = Check.H
module W = H.W

module Compare (r h : M.Point) (old child : W.State) where
  module S = H.C.Along r h
  oldEdge = W.State.obs old
  childEdge = W.State.obs child
  has = W.G.has (W.State.sites old)
  onCross : M.Point → M.Point → I.Evidence
  onCross x y with M.same (S.mir x) y
  ... | true = Sign.read (oldEdge r h) (oldEdge h x) (oldEdge x r)
  ... | false = childEdge x y
  relation : W.Rel
  relation u v with has u | has v
  ... | true | false = onCross u v
  ... | false | true = onCross v u
  ... | _ | _ = childEdge u v

compare : Bool → W.State → Maybe W.State
compare a old@(W.state (W.arc r _) xs e) with H.first a e r xs | H.push a old
... | just h | just child = just (W.state (W.State.mark child) (W.State.sites child) (Compare.relation r h old child))
... | _ | _ = nothing
compare _ _ = nothing
-- Signatures of actual colored observations in the same named order as
-- the unmodified signed cover. Exactly the undirected pair (2,6) differs.
readMasks = 50 ∷ 133 ∷ 74 ∷ 52 ∷ 137 ∷ 73 ∷ 164 ∷ 82 ∷ []
contacts : ∀ a b → let s = T.parent b in Sig.snapshot a s (compare a s) ≡ readMasks
contacts true E = refl
contacts true N = refl
contacts false E = refl
contacts false N = refl
-- The other two mate contacts cannot have the hinge color: the fixed
-- endpoint already has a hinge-colored spoke to both members of each pair.
spokes : Bool → W.State → Bool
spokes a s with Sig.labels a s | H.push a s
... | r ∷ t ∷ w ∷ v ∷ h ∷ t′ ∷ w′ ∷ v′ ∷ [] | just child with
  T.A.all (λ x → I.sameE (W.State.obs child r x) (H.hingeColor a)) (t ∷ t′ ∷ []) |
  T.A.all (λ x → I.sameE (W.State.obs child h x) (H.hingeColor a)) (v ∷ v′ ∷ [])
...   | true | true = true
...   | _ | _ = false
spokes _ _ | _ | _ = false
fixedSpokes : ∀ a b → spokes a (T.parent b) ≡ true
fixedSpokes true E = refl
fixedSpokes true N = refl
fixedSpokes false E = refl
fixedSpokes false N = refl

localE : ∀ b → T.check Audit.four Audit.three (compare true (T.parent b)) ≡ true
localE E = refl
localE N = refl
localN : ∀ b → T.check Audit.three Audit.four (compare false (T.parent b)) ≡ true
localN E = refl
localN N = refl

-- Explicit induced-subgraph witness *only for the proof*. In the old
-- peak read the first half of the rim forward, its image row backward.
reference : Axis → W.State → List Nat
reference a s with G.view a s
... | nothing = []
... | just ring with G.Ring.order ring
...   | i ∷ j ∷ k ∷ l ∷ m ∷ n ∷ o ∷ p ∷ [] = read (i ∷ j ∷ k ∷ l ∷ m ∷ p ∷ o ∷ n ∷ []) where
  peak = G.Grid.apply 3 G.forward a s
  read : List M.Point → List Nat
  read xs with T.A.all (W.G.has (W.State.sites peak)) xs | T.A.graph (W.State.obs peak) xs
  ... | true | true = M.map (λ x → Sig.row (W.State.obs s i j) (W.State.obs peak) x xs) xs
  ... | _ | _ = []
...   | _ = []
embedN : reference N Top.stripNorth ≡ readMasks
embedN = refl
embedE : reference E Top.stripEast ≡ readMasks
embedE = refl
-- Identify the color too; relative row equality alone permits a swap.
refColor : Axis → W.State → I.Evidence
refColor a s with G.view a s
... | just ring with G.Ring.order ring
...   | i ∷ j ∷ _ = W.State.obs s i j
...   | _ = I.missing
refColor _ _ | nothing = I.missing
refE : refColor E Top.stripEast ≡ I.yes
refE = refl
refN : refColor N Top.stripNorth ≡ I.no
refN = refl
peakE : T.A.check Audit.four Audit.four (G.Grid.apply 3 G.forward E Top.stripEast) ≡ true
peakE = G.Grid.Accepted.audit Top.se
peakN : T.A.check Audit.four Audit.four (G.Grid.apply 3 G.forward N Top.stripNorth) ≡ true
peakN = G.Grid.Accepted.audit Top.sn
