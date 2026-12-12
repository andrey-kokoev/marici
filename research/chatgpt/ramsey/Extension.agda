{-# OPTIONS --cubical --safe #-}
module Extension where

open import Contact public
open Both

-- A rule stores the excess over three, separately for Y and N.
Rule : Set
Rule = Color → Shape
boundary : Rule → Color → Shape
boundary r c = step (step (r c))

All : ∀ {X : Set} → X → Set
All _ = Unit

Legal : ∀ {n} → Rule → Graph n → Set
Legal r g = ∀ c → Not (Clique (step (boundary r c)) All (Edge g c))

Pass : ∀ {n} → Rule → Graph n → Row n → Set
Pass r g x = ∀ c → Not (Clique (boundary r c) (λ i → same c (x i)) (Edge g c))

-- Transport a clique along any map that preserves the required edges.
liftClique : ∀ {X Z : Set} {R : X → X → Set} {S : Z → Z → Set}
  (f : X → Z) → (∀ i j → R i j → S (f i) (f j)) →
  ∀ s {P : X → Set} {Q : Z → Set} → (∀ i → P i → Q (f i)) →
  Clique s P R → Clique s Q S
liftClique f e end a k = unit
liftClique f e (step s) a (pick i (both p k)) =
  pick (f i) (both (a i p) (liftClique f e s (λ j q → both (a j (fst q)) (e i j (snd q))) k))

-- Sufficiency: a prohibited clique must be old or contain the new site.
admit : ∀ {n r} {g : Graph n} {x} → Legal r g → Pass r g x → Legal r (add g x)
admit {r = r} {g} {x} legal pass c =
  Insert.safe (Edge g c) (λ i → same c (x i)) (boundary r c) (legal c) (pass c)

-- Necessity: both types of violation give actual cliques in the child.
restrictLegal : ∀ {n r} {g : Graph n} {x} → Legal r (add g x) → Legal r g
restrictLegal {r = r} {g} {x} legal c k = legal c
  (liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e)
    (step (boundary r c)) {All} {All} (λ i p → p) k)

necessary : ∀ {n r} {g : Graph n} {x} → Legal r (add g x) → Pass r g x
necessary {r = r} {g} {x} legal c k = legal c (pick apex (both unit
  (liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e)
    (boundary r c) {λ i → same c (x i)} {λ i → Both Unit (Edge (add g x) c apex i)}
    (λ i p → both unit p) k)))

-- E t contains an ordered sequence of rows and a proof of final legality.
E : ∀ {n} → Shape → Rule → Graph n → Set
E end r g = Legal r g
E {n} (step t) r g = Pick (Row n) (λ x → E t r (add g x))

Saturated : ∀ {n} → Rule → Graph n → Set
Saturated r g = Both (Legal r g) (Not (E (step end) r g))

prefixLegal : ∀ {n} t r (g : Graph n) → E t r g → Legal r g
prefixLegal end r g legal = legal
prefixLegal (step t) r g (pick x rest) = restrictLegal {r = r} {g = g} {x = x}
  (prefixLegal t r (add g x) rest)

stops : ∀ {n} t r (g : Graph n) → Saturated r g → Not (E (step t) r g)
stops t r g sat (pick x rest) = snd sat (pick x (prefixLegal t r (add g x) rest))
