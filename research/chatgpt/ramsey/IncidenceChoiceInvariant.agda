{-# OPTIONS --cubical --safe #-}
module IncidenceChoiceInvariant where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import OpenedBoundaryBank as O
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
open import IsolatedGraphMove using (Slot; here; there; name; Iso; Pos; Void; absurd; sign; firstBirth; Proposal)

sym : ∀ {A : Set} {a b : A} → a ≡ b → b ≡ a
sym refl = refl
no : false ≡ true → Void
no ()
ap = R.ap
chain = R.join

-- Evidence about occurrences, not just values. Two equal list entries
-- are two candidate positions, even if their stored names are equal.
module Scan {A : Set} (eq edge : A → A → Bool) (vs : List A) (a b : A) (p : A → Bool) where
  module C = O.Open eq edge vs a b
  Hit : ∀ {xs} → Slot xs → Set
  Hit i = p (name i) ≡ true
  data Spec (xs : List A) : C.Choice → Set where
    none : (∀ (i : Slot xs) → Hit i → Void) → Spec xs C.none
    one : ∀ (i : Slot xs) → Hit i → (∀ j → Hit j → j ≡ i) → Spec xs (C.one (name i))
    many : ∀ (i j : Slot xs) → Hit i → Hit j → (i ≡ j → Void) → Spec xs C.many
  liftFalse : ∀ {x xs c} → p x ≡ false → Spec xs c → Spec (x ∷ xs) c
  liftFalse h (none n) = none λ { here t → no (chain (sym h) t) ; (there j) t → n j t }
  liftFalse h (one i t u) = one (there i) t λ { here s → absurd (no (chain (sym h) s)) ; (there j) s → ap there (u j s) }
  liftFalse h (many i j s t d) = many (there i) (there j) s t (λ e → d (tailEq e)) where
    tailEq : ∀ {x xs} {i j : Slot {A} xs} → there {x = x} i ≡ there j → i ≡ j
    tailEq {i = i} e = ap (λ { here → i ; (there k) → k }) e
  add : A → C.Choice → C.Choice
  add x C.none = C.one x
  add x (C.one _) = C.many
  add x C.many = C.many
  liftTrue : ∀ {x xs c} → p x ≡ true → Spec xs c → Spec (x ∷ xs) (add x c)
  liftTrue h (none n) = one here h λ { here _ → refl ; (there j) t → absurd (n j t) }
  liftTrue h (one i t _) = many here (there i) h t (λ ())
  liftTrue h (many i j s t _) = many here (there i) h s (λ ())
  scan : ∀ xs → Spec xs (C.choose p xs)
  scan [] = none λ ()
  scan (x ∷ xs) with p x in h
  ... | false = liftFalse h (scan xs)
  ... | true with C.choose p xs | scan xs
  ...   | C.none | s = liftTrue h s
  ...   | C.one _ | s = liftTrue h s
  ...   | C.many | s = liftTrue h s

module Compare (g h : J.Graph) (e : Iso g h) (a b : J.Graph.X g) (c d : J.Graph.X h)
               (p : J.Graph.X g → Bool) (q : J.Graph.X h → Bool)
               (pres : ∀ i → p (name i) ≡ q (name (Iso.f e i))) where
  module G = Scan (J.Graph.eq g) (J.Graph.edge g) (J.Graph.sites g) a b p
  module H = Scan (J.Graph.eq h) (J.Graph.edge h) (J.Graph.sites h) c d q
  open Iso e
  push : ∀ i → G.Hit i → H.Hit (f i)
  push i t = chain (sym (pres i)) t
  pull : ∀ j → H.Hit j → G.Hit (inv j)
  pull j t = chain (pres (inv j)) (chain (ap (λ k → q (name k)) (right j)) t)
  inj : ∀ i j → f i ≡ f j → i ≡ j
  inj i j s = chain (sym (left i)) (chain (ap inv s) (left j))
  data Agree : G.C.Choice → H.C.Choice → Set where
    none : Agree G.C.none H.C.none
    one : ∀ i → Agree (G.C.one (name i)) (H.C.one (name (f i)))
    many : Agree G.C.many H.C.many
  compare : ∀ {u v} → G.Spec (J.Graph.sites g) u → H.Spec (J.Graph.sites h) v → Agree u v
  compare (G.none _) (H.none _) = none
  compare (G.none n) (H.one j t _) = absurd (n (inv j) (pull j t))
  compare (G.none n) (H.many j _ t _ _) = absurd (n (inv j) (pull j t))
  compare (G.one i s _) (H.none n) = absurd (n (f i) (push i s))
  compare (G.one i s _) (H.one j _ u) with sym (u (f i) (push i s))
  ... | refl = one i
  compare (G.one i _ u) (H.many j k t w ne) = absurd (ne (chain (sym (right j)) (chain (ap f (chain (u (inv j) (pull j t)) (sym (u (inv k) (pull k w))))) (right k))))
  compare (G.many i _ s _ _) (H.none n) = absurd (n (f i) (push i s))
  compare (G.many i j s t ne) (H.one k _ u) = absurd (ne (inj i j (chain (u (f i) (push i s)) (sym (u (f j) (push j t))))))
  compare (G.many _ _ _ _ _) (H.many _ _ _ _ _) = many
  invariant = compare (G.scan (J.Graph.sites g)) (H.scan (J.Graph.sites h))

-- An incidence test whose preservation is proved, not assumed: read the
-- neighbors of a live root. This works for arbitrary presentations.
module Neighbors (g h : J.Graph) (e : Iso g h) (root tip : Pos g) where
  module N = Compare g h e (name root) (name tip) (name (Iso.f e root)) (name (Iso.f e tip))
    (J.Graph.edge g (name root)) (J.Graph.edge h (name (Iso.f e root))) (Iso.edges e root)
  neighborsAgree = N.invariant

-- The singleton-to-pair boundary on the return journey. Swap the two
-- live positions but keep the directed mark. Use the real reader.
swapped = J.sub (J.tip ∷ J.root ∷ []) (J.arc J.root J.tip)
swap : ∀ {A B : Set} {a b : A} {x y : B} → Slot (a ∷ b ∷ []) → Slot (x ∷ y ∷ [])
swap here = there here
swap (there here) = here
swap (there (there ()))
pairIso : Iso R.pair swapped
pairIso = record { f = swap ; inv = swap
  ; left = λ { here → refl ; (there here) → refl }
  ; right = λ { here → refl ; (there here) → refl }
  ; markKind = refl ; marks = λ { here → refl ; (there here) → refl }
  ; edges = λ { here here → refl ; here (there here) → refl ; (there here) here → refl ; (there here) (there here) → refl } }
module Test = Neighbors R.pair swapped pairIso here (there here)
selectedTip : Test.N.Agree (Test.N.G.C.one J.tip) (Test.N.H.C.one J.tip)
selectedTip = Test.neighborsAgree
pairDown : R.down swapped ≡ J.to R.one
pairDown = refl
singletonUp : R.up J.single ≡ J.to R.birthPair
singletonUp = refl
