{-# OPTIONS --cubical --safe #-}
module Forecast where
open import TransversalStep public
open Both

-- A plan specifies all rows, including contacts between future sites.
-- The order and labels of the old sites are fixed.
data Plan (n : Shape) : Shape → Set where
  done : Plan n end
  next : ∀ {t} → Row n → Plan (step n) t → Plan n (step t)

Accept : ∀ {n t} → Rule → Graph n → Plan n t → Set
Accept r g done = Legal r g
Accept r g (next x p) = Accept r (add g x) p

prefix : ∀ {n t} r (g : Graph n) (p : Plan n t) → Accept r g p → Legal r g
prefix r g done a = a
prefix r g (next x p) a = restrictLegal {r = r} {g} {x} (prefix r (add g x) p a)

-- A one-way simulation suffices. Use both directions for equality of tests.
-- Layer c s compares cliques of order s+1 in every subset P.
record Trivial : Set₁ where
  constructor trivial
record Layers (A B : Set₁) : Set₁ where
  constructor layers
  field head : A
        rest : B
open Layers

module Compare {n} (g h : Graph n) where
  Layer : Color → Shape → Set₁
  Layer c s = ∀ (P : Site n → Set) → Clique (step s) P (Edge g c) → Clique (step s) P (Edge h c)

  -- Start at the boundary. A singleton requires no edge information.
  Window : Color → Shape → Shape → Set₁
  Window c s end = Trivial
  Window c end (step t) = Trivial
  Window c (step s) (step t) = Layers (Layer c (step s)) (Window c s t)

  top : ∀ c s t → Window c s (step t) → Layer c s
  top c end t w P (pick i (both p _)) = pick i (both p unit)
  top c (step s) t w = head w

  Know : Rule → Shape → Set₁
  Know r t = ∀ c → Window c (step (r c)) t

module Move {n} (g h : Graph n) (x : Row n) where
  module Old = Compare g h
  module New = Compare (add g x) (add h x)

  -- Each clique in the child either stays wholly in the parent or uses
  -- the new site. In the latter case its old part is one order smaller.
  raise : ∀ c s → Old.Layer c (step s) → Old.Layer c s → New.Layer c (step s)
  raise c s large small P q with Insert.split (Edge g c) (λ i → same c (x i)) (step s) P q
  ... | Insert.left oldQ = liftClique {R = Edge h c} {S = Edge (add h x) c}
      old (λ i j e → e) (step (step s)) {λ i → P (old i)} {P} (λ i p → p)
      (large (λ i → P (old i)) oldQ)
  ... | Insert.right (both v link) = pick apex (both v
      (liftClique {R = Edge h c} {S = Edge (add h x) c} old (λ i j e → e)
        (step s) {λ i → Both (P (old i)) (same c (x i))}
        {λ i → Both (P i) (Edge (add h x) c apex i)} (λ i p → p)
        (small (λ i → Both (P (old i)) (same c (x i))) link)))

  advance : ∀ c s t → Old.Window c s (step t) → New.Window c s t
  advance c s end w = trivial
  advance c end (step t) w = trivial
  advance c (step s) (step t) w = layers
    (raise c s (head w) (Old.top c s t (rest w))) (advance c s t (rest w))

-- If all the indicated clique tests transfer from g to h, then legality
-- of any fixed plan on h transfers back to a legal g.
predict : ∀ {n t} r (g h : Graph n) (p : Plan n t) → Legal r g →
  Compare.Know g h r t → Accept r h p → Accept r g p
predict r g h done legal w a = legal
predict {t = step t} r g h (next x p) legal w a =
  predict r (add g x) (add h x) p (admit {r = r} {g} {x} legal pass)
    (λ c → Move.advance g h x c (step (r c)) t (w c)) a where
    pass : Pass r g x
    pass c q = necessary {r = r} {h} {x} (prefix r (add h x) p a) c
      (head (w c) (λ i → same c (x i)) q)

Future : ∀ {n} → Rule → Graph n → Graph n → Set
Future {n} r g h = ∀ t (p : Plan n t) → Both (Accept r g p → Accept r h p) (Accept r h p → Accept r g p)

-- Continuation equivalence is preserved by the same row on both sides.
shift : ∀ {n} r (g h : Graph n) x → Future r g h → Future r (add g x) (add h x)
shift r g h x eq t p = eq (step t) (next x p)

-- Any description that answers all plan tests must distinguish graphs
-- with different futures. This concerns information, not encoding length.
coarsest : ∀ {n} {D : Set} r (describe : Graph n → D)
  (answer : ∀ t → D → Plan n t → Set) →
  (∀ g t p → Both (Accept r g p → answer t (describe g) p) (answer t (describe g) p → Accept r g p)) →
  ∀ g h → describe g ≡ describe h → Future r g h
coarsest r describe answer exact g h equal t p = both
  (λ a → snd (exact h t p) (transfer equal (fst (exact g t p) a)))
  (λ a → snd (exact g t p) (back equal (fst (exact h t p) a))) where
  transfer : ∀ {d e} → d ≡ e → answer t d p → answer t e p
  transfer refl a = a
  back : ∀ {d e} → d ≡ e → answer t e p → answer t d p
  back refl a = a
