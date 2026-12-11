{-# OPTIONS --safe --cubical #-}
module PGAReverseMarkTest where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGARootProjection as R
import PGAInheritedRelation as I
import ReflectedPGACarrier as C
import PGAHingeObstruction as H

-- Reverse the mark and walk the same boundary backwards. Relate points
-- with the same seed/copy incidence in the two forward constructions.
module Reverse {X L : Set} (eq : X → X → Bool) (join : X → X → L)
               (mirror : L → X → X) (p q : X) (rest : List X) where
  module G = I.Grow eq join mirror (λ _ _ _ _ → false)
  rev : List X → List X → List X
  rev [] acc = acc
  rev (x ∷ xs) acc = rev xs (x ∷ acc)
  copies : List X → List L → List X
  copies xs [] = xs
  copies xs (l ∷ ls) = M.map (mirror l) xs M.++ copies xs ls
  layout : X → X → List X → List X
  layout a b tail = copies (a ∷ b ∷ tail) (G.lines b (G.close tail a))
  source = layout p q rest
  target = layout q p (rev rest [])
  -- Emit all witnesses, not a selected endpoint history.
  hits : X → List X → List X → List X
  hits x (a ∷ as) (b ∷ bs) with eq a x
  ... | true = b ∷ hits x as bs
  ... | false = hits x as bs
  hits _ _ _ = []
  images : X → List X
  images x = hits x source target

module S = Reverse M.same M.join M.mirror M.p M.q M.rest
all : ∀ {A : Set} → (A → Bool) → List A → Bool
all = M.all
round : M.Point → Bool
round x with S.images x
... | [] = false
... | y ∷ ys = C.and (all (M.same y) ys) (C.and (M.contains S.source y) (all (M.same x) (S.images y)))
involution : all round S.source ≡ true
involution = refl
fold : (M.Point → I.Evidence) → List M.Point → I.Evidence
fold f [] = I.missing
fold f (x ∷ xs) = I.merge (f x) (fold f xs)
-- Hypothetical preservation. Do NOT use this relation in growth.
candidate : I.G.Rel
candidate x y = I.merge (R.Peak.relation x y) (fold (λ a → fold (R.Peak.relation a) (S.images y)) (S.images x))
coverage : I.Audit.tally (λ a b → I.Audit.val {M.Point} (candidate a b)) M.expected ≡ 74
coverage = refl

-- Six distinct-pair tests plus the five other edges of a proposed four.
-- If these five are red in a valid completion, x--y must be blue.
five : M.Point → M.Point → M.Point → M.Point → I.Evidence
five a b x y with M.same a b | M.same a x | M.same a y | M.same b x | M.same b y | M.same x y
... | false | false | false | false | false | false = H.infer (candidate a b) (candidate a x) (candidate a y) (candidate b x) (candidate b y)
... | _ | _ | _ | _ | _ | _ = I.missing

-- Fixed witnesses for this rejection certificate only, not for the move.
a = M.a
b = M.r
x = M.point 2 4
y = M.point 3 3
h = M.point 1 3
j = M.point 2 3
ab : candidate a b ≡ I.no
ab = refl
ax : candidate a x ≡ I.no
ax = refl
by : candidate b y ≡ I.no
by = refl
ay : five M.p h a y ≡ I.no
ay = refl
bx : five M.q j b x ≡ I.no
bx = refl
xy : five M.p h x y ≡ I.no
xy = refl

-- There is no total Ramsey relation extending the proposed union.
module Reject (edge : M.Point → M.Point → Bool)
  (extends : ∀ i j k → candidate i j ≡ H.bit k → edge i j ≡ k)
  (ban : ∀ i j k l c → M.same i j ≡ false → M.same i k ≡ false → M.same i l ≡ false →
    M.same j k ≡ false → M.same j l ≡ false → M.same k l ≡ false →
    edge i j ≡ c → edge i k ≡ c → edge i l ≡ c → edge j k ≡ c → edge j l ≡ c → edge k l ≡ c → H.Empty) where
  red : ∀ i j → candidate i j ≡ I.yes → edge i j ≡ true
  red = λ i j → extends i j true
  blue : ∀ i j → candidate i j ≡ I.no → edge i j ≡ false
  blue = λ i j → extends i j false
  not-ay = ban M.p h a y true refl refl refl refl refl refl (red M.p h refl) (red M.p a refl) (red M.p y refl) (red h a refl) (red h y refl)
  not-bx = ban M.q j b x true refl refl refl refl refl refl (red M.q j refl) (red M.q b refl) (red M.q x refl) (red j b refl) (red j x refl)
  not-xy = ban M.p h x y true refl refl refl refl refl refl (red M.p h refl) (red M.p x refl) (red M.p y refl) (red h x refl) (red h y refl)
  impossible : H.Empty
  impossible = ban a b x y false refl refl refl refl refl refl (blue a b ab) (blue a x ax)
    (H.flip-law true _ not-ay) (H.flip-law true _ not-bx) (blue b y by) (H.flip-law true _ not-xy)
