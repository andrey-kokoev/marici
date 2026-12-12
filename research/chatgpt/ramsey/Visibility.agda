{-# OPTIONS --cubical --safe #-}
module Visibility where
open import PairObservation public
open Both

-- The two budgets are independent. Delete old sites only. A full plan
-- names the original sites; entries for deleted sites are ignored.
data Le : Shape → Shape → Set where
  zeroLe : ∀ {s} → Le end s
  up : ∀ {s t} → Le s t → Le (step s) (step t)
weaken : ∀ {s t} → Le s t → Le s (step t)
weaken zeroLe = zeroLe
weaken (up p) = up (weaken p)
idLe : ∀ s → Le s s
idLe end = zeroLe
idLe (step s) = up (idLe s)

data Mask : Shape → Shape → Set where
  nil : Mask end end
  omit : ∀ {n d} → Mask n d → Mask (step n) (step d)
  retain : ∀ {n d} → Mask n d → Mask (step n) d

Keep : ∀ {n d} → Mask n d → Site n → Set
Keep (omit m) apex = Void
Keep (omit m) (old i) = Keep m i
Keep (retain m) apex = Unit
Keep (retain m) (old i) = Keep m i
full : ∀ n → Mask n end
full end = nil
full (step n) = retain (full n)
Zero : Shape → Set
Zero end = Unit
Zero (step d) = Void
kept : ∀ {n d} (m : Mask n d) → Zero d → ∀ i → Keep m i
kept (omit m) ()
kept (retain m) z apex = unit
kept (retain m) z (old i) = kept m z i

-- Hit every prohibited clique: no prohibited clique survives entirely
-- on kept sites. Each new site is retained, even when it is added late.
Clear : ∀ {n t d} → Rule → Graph n → Mask n d → Plan n t → Set
Clear r g m done = ∀ k → Not (Clique (step (boundary r k)) (Keep m) (Edge g k))
Clear r g m (next x p) = Clear r (add g x) (retain m) p
Survives : ∀ {n t d} → Rule → Graph n → Mask n d → Plan n t → Set
Survives r g m done = Pick Color (λ k → Clique (step (boundary r k)) (Keep m) (Edge g k))
Survives r g m (next x p) = Survives r (add g x) (retain m) p

uncut : ∀ {n t} r (g : Graph n) (m : Mask n end) (p : Plan n t) →
  Both (Clear r g m p → Accept r g p) (Accept r g p → Clear r g m p)
uncut r g m done = both
  (λ clear k q → clear k (Insert.mapP (Edge g k) All _ {All} {Keep m} (λ i _ → kept m unit i) q))
  (λ legal k q → legal k (Insert.mapP (Edge g k) All _ {Keep m} {All} (λ _ _ → unit) q))
uncut r g m (next x p) = uncut r (add g x) (retain m) p

keepDec : ∀ {n d} (m : Mask n d) i → Dec (Keep m i)
keepDec (omit m) apex = no (λ ())
keepDec (omit m) (old i) = keepDec m i
keepDec (retain m) apex = yes unit
keepDec (retain m) (old i) = keepDec m i

data Choice (A B : Set) : Set where
  first : A → Choice A B
  second : B → Choice A B
inspect : ∀ {n d t} r (g : Graph n) (m : Mask n d) (p : Plan n t) →
  Choice (Clear r g m p) (Survives r g m p)
inspect r g m (next x p) = inspect r (add g x) (retain m) p
inspect r g m done with cliqueDec g Y (step (boundary r Y)) (Keep m) (keepDec m)
... | yes q = second (pick Y q)
... | no y with cliqueDec g N (step (boundary r N)) (Keep m) (keepDec m)
...   | yes q = second (pick N q)
...   | no n = first λ { Y → y ; N → n }
conflict : ∀ {n d t} r (g : Graph n) (m : Mask n d) (p : Plan n t) →
  Clear r g m p → Not (Survives r g m p)
conflict r g m done ok (pick k q) = ok k q
conflict r g m (next x p) = conflict r (add g x) (retain m) p

module Budget {n} (r : Rule) (g h : Graph n) where
  Agree : Shape → Shape → Set
  Agree D T = ∀ {d t} → Le d D → Le t T → (m : Mask n d) (p : Plan n t) →
    Both (Clear r g m p → Clear r h m p) (Clear r h m p → Clear r g m p)
  lessDeletion : ∀ D T → Agree (step D) T → Agree D T
  lessDeletion D T eq a = eq (weaken a)
  lessGrowth : ∀ D T → Agree D (step T) → Agree D T
  lessGrowth D T eq a b = eq a (weaken b)
  base : Future r g h → ∀ T → Agree end T
  base eq T zeroLe b m p = both
    (λ a → snd (uncut r h m p) (fst (eq _ p) (fst (uncut r g m p) a)))
    (λ a → snd (uncut r g m p) (snd (eq _ p) (fst (uncut r h m p) a)))
  recoverBase : (∀ T → Agree end T) → Future r g h
  recoverBase eq t p = both
    (λ a → fst (uncut r h m p) (fst test (snd (uncut r g m p) a)))
    (λ a → fst (uncut r g m p) (snd test (snd (uncut r h m p) a))) where
    m = full n
    test = eq t zeroLe (idLe t) m p

  -- A distinguishing deletion must hit all violations on one side and
  -- avoid all old sites of one prohibited clique on the other side.
  Split : ∀ {d t} → Mask n d → Plan n t → Set
  Split m p = Choice (Both (Clear r g m p) (Survives r h m p))
                     (Both (Clear r h m p) (Survives r g m p))
  Separate : Shape → Shape → Set
  Separate D T = Pick Shape λ d → Pick Shape λ t → Both (Le d D) (Both (Le t T)
    (Pick (Mask n d) λ m → Pick (Plan n t) (Split m)))
  excludes : ∀ D T → Agree D T → Not (Separate D T)
  excludes D T eq (pick d (pick t (both a (both b (pick m (pick p (first (both ok q)))))))) =
    conflict r h m p (fst (eq a b m p) ok) q
  excludes D T eq (pick d (pick t (both a (both b (pick m (pick p (second (both ok q)))))))) =
    conflict r g m p (snd (eq a b m p) ok) q
  complete : ∀ D T → Not (Separate D T) → Agree D T
  complete D T none {d} {t} a b m p = both fwd rev where
    deny : Not (Split m p)
    deny s = none (pick d (pick t (both a (both b (pick m (pick p s))))))
    fwd : Clear r g m p → Clear r h m p
    fwd ok with inspect r h m p
    ... | first yesH = yesH
    ... | second q with deny (first (both ok q))
    ...   | ()
    rev : Clear r h m p → Clear r g m p
    rev ok with inspect r g m p
    ... | first yesG = yesG
    ... | second q with deny (second (both ok q))
    ...   | ()
