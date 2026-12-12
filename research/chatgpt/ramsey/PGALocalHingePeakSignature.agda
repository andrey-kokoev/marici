{-# OPTIONS --safe --cubical #-}
module PGALocalHingePeakSignature where

-- Read only: name the old vertices in a common order on all four real
-- outputs. Never use these masks or this traversal to construct a move.
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Nat using (Nat; _+_; _*_)
import PGALocalObservedHingeCheck as Check
import PGALocalSignedMirrorCheck as Old
import PGALocalCycleFold as CF
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAInheritedRelation as I
open import PGALocalPathExecution using (Axis; E; N)
module H = Check.H
module W = H.W
module F = CF.Fold Ref.chart
labels : Bool → W.State → List M.Point
labels a s with F.cycleOrder (H.hingeColor a) (W.State.obs s) (W.State.sites s)
... | r ∷ h ∷ v ∷ w ∷ t ∷ [] = r ∷ t ∷ w ∷ v ∷ h ∷ mir t ∷ mir w ∷ mir v ∷ [] where
  mir = M.mirror (M.join r h)
... | _ = []
row : I.Evidence → W.Rel → M.Point → List M.Point → Nat
row k e x [] = 0
row k e x (y ∷ ys) with I.sameE (e x y) k
... | true = 1 + 2 * row k e x ys
... | false = 2 * row k e x ys
snapshot : Bool → W.State → Maybe W.State → List Nat
snapshot a s nothing = []
snapshot a s (just child) = read (labels a s) where
  read : List M.Point → List Nat
  read ns with Old.A.all (W.G.has (W.State.sites child)) ns | Old.A.graph (W.State.obs child) ns
  ... | true | true = M.map (λ x → row (H.hingeColor a) (W.State.obs child) x ns) ns
  ... | _ | _ = []
masks = 50 ∷ 133 ∷ 10 ∷ 52 ∷ 137 ∷ 73 ∷ 160 ∷ 82 ∷ []
actual : ∀ a b → let s = Old.parent b in snapshot a s (H.push a s) ≡ masks
actual true E = refl
actual true N = refl
actual false E = refl
actual false N = refl
