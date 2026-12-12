{-# OPTIONS --safe --cubical #-}
module PGALocalPathExecution where

open import Agda.Builtin.Nat using (Nat; suc; zero)
open import Agda.Builtin.Bool using (true)
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)
import PGALocalTrace as T
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (module Test; Level; one; two; three; four)
import PGALocalReverseGate as Gates

data Axis : Set where E N : Axis
data Bound : Nat → Set where
  b0 : Bound 0
  b1 : Bound 1
  b2 : Bound 2
  b3 : Bound 3
prev : ∀ {i} → Bound (suc i) → Bound i
prev b1 = b0
prev b2 = b1
prev b3 = b2
level : ∀ {i} → Bound i → Level
level b0 = one
level b1 = two
level b2 = three
level b3 = four

module Executor (π : Plane) {Edit : Set}
  (run : Edit → Walk.State π → Walk.State π) (inv : Edit → Edit)
  (Enabled : Edit → Walk.State π → Set)
  (back : ∀ {a s} → Enabled a s → Enabled (inv a) (run a s))
  (undo : ∀ {a s} → Enabled a s → run (inv a) (run a s) ≡ s) where
  private module W = Walk π
  open T.Kernel run inv Enabled back undo
  open W using (State)
  open W.State
  open Plane π using (Point)
  data Sub : List Point → List Point → Set where
    nil : ∀ {xs} → Sub [] xs
    keep : ∀ {x xs ys} → Sub xs ys → Sub (x ∷ xs) (x ∷ ys)
    skip : ∀ {x xs ys} → Sub xs ys → Sub xs (x ∷ ys)
  -- Select from the live input. No coordinate or path argument is available.
  Scripts = Axis → State → Program
  _++_ : Program → Program → Program
  [] ++ ys = ys
  (x ∷ xs) ++ ys = x ∷ (xs ++ ys)
  module Execution {Policy : Set} (allowed : Nat → Policy → Axis → State → Program) (push pull : Policy) where
    apply : Nat → Policy → Axis → State → State
    apply k select axis s = execute (allowed k select axis s) s
    up down : ∀ {i j} → Path i j → State → State
    up start s = s
    up (east {j = j} p) s = apply j push E (up p s)
    up (north {i = i} p) s = apply i push N (up p s)
    down start s = s
    down (east {j = j} p) s = down p (apply j pull E s)
    down (north {i = i} p) s = down p (apply i pull N s)
    tour : ∀ {i j} → Path i j → State → State
    tour p s = down p (up p s)
    record Accepted (k : Nat) (axis : Axis) (s : State) (i j : Level) : Set where
      private
        f = allowed k push axis s
        r = allowed k pull axis (execute f s)
      field
        trace : Trace f r s
        retained : Sub (sites s) (sites (execute f s))
        colors : ∀ x y → W.G.has (sites s) x ≡ true → W.G.has (sites s) y ≡ true → obs (execute f s) x y ≡ obs s x y
        audit : Test.check π i j (execute f s) ≡ true
    -- Actual prefixes only. Neither the prefix nor its certificate enters execute.
    module Proof
      (ce : ∀ {i j} (bi : Bound (suc i)) (bj : Bound j) (p : Path i j) → Accepted j E (up p W.start) (level bi) (level bj))
      (cn : ∀ {i j} (bi : Bound i) (bj : Bound (suc j)) (p : Path i j) → Accepted i N (up p W.start) (level bi) (level bj)) where
      once : ∀ {i j} (bi : Bound i) (bj : Bound j) (p : Path i j) → tour p W.start ≡ W.start
      once bi bj start = refl
      once bi bj (east p) rewrite exact (Accepted.trace (ce bi bj p)) = once (prev bi) bj p
      once bi bj (north p) rewrite exact (Accepted.trace (cn bi bj p)) = once bi (prev bj) p
      double : (p q : Path 3 3) → tour q (tour p W.start) ≡ W.start
      double p q rewrite once b3 b3 p = once b3 b3 q
      peak : (p : Path 3 3) → Test.check π four four (up p W.start) ≡ true
      peak (east p) = Accepted.audit (ce b3 b3 p)
      peak (north p) = Accepted.audit (cn b3 b3 p)

  -- A bounded repeat calls the same operation on each new live state.
  -- Neither its selector nor its operation receives the fuel.
  data Plan : Set where
    onceOnly : Program → Plan
    repeatLive : (State → Program) → Plan
  Plans = Axis → State → Plan
  repeat : Nat → (State → Program) → State → Program
  repeat zero f s = []
  repeat (suc k) f s with f s
  ... | [] = []
  ... | p@(x ∷ xs) = p ++ repeat k f (execute p s)
  budget : Nat → Plans → Axis → State → Program
  budget zero f a s = []
  budget (suc k) f a s with f a s
  ... | onceOnly p = p
  ... | repeatLive op = repeat (suc k) op s
  module WithPlans (push pull : Plans) = Execution budget push pull
  module With (push pull : Scripts) where
    allowed : Nat → Scripts → Axis → State → Program
    allowed zero _ _ _ = []
    allowed (suc _) f a s = f a s
    open Execution allowed push pull public

module Run (π : Plane) (origin tip : Plane.Point π) where
  module G = Gates.Gate π origin tip
  open Executor π G.run G.inv G.Enabled G.back G.undo public
