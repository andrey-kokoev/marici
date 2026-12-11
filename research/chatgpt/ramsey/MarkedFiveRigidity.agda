{-# OPTIONS --cubical --safe #-}
module MarkedFiveRigidity where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
open P using (Pos; p0; p1; p2; p3; p4; and; or; iff; eq; all)

-- A simple signed K5, in arbitrary labels with the marked red edge first.
-- Nine independent bits remain. There is no cycle or subdivision premise.
record Rest : Set where
  constructor bits
  field ax ay az bx by bz xy xz yz : Bool
open Rest
red : Rest → Pos → Pos → Bool
red r p0 p1 = true
red r p0 p2 = ax r
red r p0 p3 = ay r
red r p0 p4 = az r
red r p1 p2 = bx r
red r p1 p3 = by r
red r p1 p4 = bz r
red r p2 p3 = xy r
red r p2 p4 = xz r
red r p3 p4 = yz r
red r p1 p0 = true
red r p2 p0 = ax r
red r p3 p0 = ay r
red r p4 p0 = az r
red r p2 p1 = bx r
red r p3 p1 = by r
red r p4 p1 = bz r
red r p3 p2 = xy r
red r p4 p2 = xz r
red r p4 p3 = yz r
red _ _ _ = false
not : Bool → Bool
not true = false
not false = true
legal : Rest → Bool
legal r = all λ i → all λ j → all λ k → or (eq i j) (or (eq j k) (or (eq i k) (not (and (iff (red r i j) (red r j k)) (iff (red r j k) (red r k i))))))

-- Read only the two incidences to the marked edge. In a legal output
-- they distinguish all three new roles. p2,p3,p4 in the codomain are
-- right arm, hub, left arm, respectively (PairForwardSeed.at).
role : (Pos → Pos → Bool) → Pos → Pos
role e p0 = p0
role e p1 = p1
role e i with e p0 i | e p1 i
... | true | _ = p4
... | false | true = p2
... | false | false = p3
pick : (Pos → Pos) → Pos → Pos
pick h p0 = p0
pick h p1 = p1
pick h k with eq (h p2) k
... | true = p2
... | false with eq (h p3) k
...   | true = p3
...   | false = p4
cone : Pos → Pos → Bool
cone i j = P.edge (P.at i) (P.at j)
certificate : Rest → Bool
certificate r = and (all (λ i → and (eq (inv (h i)) i) (eq (h (inv i)) i)))
  (all (λ i → all (λ j → iff (red r i j) (cone (h i) (h j))))) where
  h = role (red r)
  inv = pick h

-- Exhaustion is confined to the proof. Specialize the closed Boolean
-- identity to arbitrary input, rather than merely reporting a test count.
both : (Bool → Bool) → Bool
both f = and (f false) (f true)
left : ∀ a b → and a b ≡ true → a ≡ true
left true b e = refl
left false b ()
right : ∀ a b → and a b ≡ true → b ≡ true
right true b e = e
right false b ()
atBit : ∀ f → both f ≡ true → (b : Bool) → f b ≡ true
atBit f e false = left (f false) (f true) e
atBit f e true = right (f false) _ e
law : Rest → Bool
law r = or (not (legal r)) (certificate r)
identity : both (λ a → both λ b → both λ c → both λ d → both λ e → both λ f → both λ g → both λ h → both λ i → law (bits a b c d e f g h i)) ≡ true
identity = refl
specialize : (r : Rest) → law r ≡ true
specialize (bits a b c d e f g h i) = atBit I (atBit H (atBit G (atBit F (atBit E (atBit D (atBit C (atBit B (atBit A identity a) b) c) d) e) f) g) h) i where
  L : Bool → Bool → Bool → Bool → Bool → Bool → Bool → Bool → Bool → Bool
  L = λ a b c d e f g h i → law (bits a b c d e f g h i)
  I = L a b c d e f g h
  H = λ h → both (L a b c d e f g h)
  G = λ g → both λ h → both (L a b c d e f g h)
  F = λ f → both λ g → both λ h → both (L a b c d e f g h)
  E = λ e → both λ f → both λ g → both λ h → both (L a b c d e f g h)
  D = λ d → both λ e → both λ f → both λ g → both λ h → both (L a b c d e f g h)
  C = λ c → both λ d → both λ e → both λ f → both λ g → both λ h → both (L a b c d e f g h)
  B = λ b → both λ c → both λ d → both λ e → both λ f → both λ g → both λ h → both (L a b c d e f g h)
  A = λ a → both λ b → both λ c → both λ d → both λ e → both λ f → both λ g → both λ h → both (L a b c d e f g h)
forced : (r : Rest) → legal r ≡ true → certificate r ≡ true
forced r ok with legal r | specialize r
... | true | proof = proof
... | false | _ with ok
...   | ()
