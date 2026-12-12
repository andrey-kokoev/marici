{-# OPTIONS --cubical --safe #-}
module PairObservation where
open import Forecast public
open Both

-- Restrict to two distinct positions, in the supplied order. A one-bit
-- observation of this restriction suffices for every rule in Extension.
twoSites = step (step end)
bit : Color → Graph twoSites
bit k = add (add empty (λ ())) (λ _ → k)

contact : ∀ {n} → Graph n → (i j : Site n) → Not (i ≡ j) → Color
contact empty ()
contact (add g x) apex apex ne with ne refl
... | ()
contact (add g x) (old i) apex ne = x i
contact (add g x) apex (old i) ne = x i
contact (add g x) (old i) (old j) ne = contact g i j (λ e → ne (cong old e))

-- Add k sites, all new pairs Y. The target Y order increases by one
-- per step. The N prohibition has fixed order at least three.
yPlan : ∀ {n} k → Plan n k
yPlan end = done
yPlan (step k) = next (λ _ → Y) (yPlan k)

Full : ∀ {n} → Graph n → Shape → Set
Full g s = Clique s All (Edge g Y)
raiseFull : ∀ {n} (g : Graph n) s → Full g s → Full (add g (λ _ → Y)) (step s)
raiseFull g s q = pick apex (both unit
  (liftClique {R = Edge g Y} {S = Edge (add g (λ _ → Y)) Y} old (λ i j e → e)
    s {All} {λ i → Both Unit (Edge (add g (λ _ → Y)) Y apex i)} (λ _ _ → both unit unit) q))

avoidNext : ∀ {n} (g : Graph n) s → Not (Full g s) → Not (Full (add g (λ _ → Y)) (step s))
avoidNext g s none = Insert.safe (Edge g Y) All s
  (λ { (pick i (both _ q)) → none (Insert.mapP (Edge g Y) All s
    {λ j → Both Unit (Edge g Y i j)} {All} (λ _ _ → unit) q) }) none

-- Run the plan from a graph with a Y clique of the indicated order,
-- or from one without such a clique and without the prohibited N clique.
plus : Shape → Shape → Shape
plus end s = s
plus (step k) s = plus k (step s)

bad : ∀ {n} r (g : Graph n) k s → plus k s ≡ step (boundary r Y) →
  Full g s → Not (Accept r g (yPlan k))
bad r g end .(step (boundary r Y)) refl q legal = legal Y q
bad r g (step k) s e q = bad r (add g (λ _ → Y)) k (step s) e (raiseFull g s q)

NoN : ∀ {n} → Rule → Graph n → Set
NoN r g = Not (Clique (step (boundary r N)) All (Edge g N))
good : ∀ {n} r (g : Graph n) k s → plus k s ≡ step (boundary r Y) →
  Not (Full g s) → NoN r g → Accept r g (yPlan k)
good r g end .(step (boundary r Y)) refl clear nn Y = clear
good r g end .(step (boundary r Y)) refl clear nn N = nn
good r g (step k) s e clear nn = good r (add g (λ _ → Y)) k (step s) e
  (avoidNext g s clear) (Insert.safe (Edge g N) (λ _ → Void) (boundary r N) nn
    (λ { (pick i (both () _)) }))

count : ∀ k s → plus k (step s) ≡ step (plus k s)
count end s = refl
count (step k) s = count k (step s)
zero : ∀ k → plus k end ≡ k
zero end = refl
zero (step k) rewrite count k end | zero k = refl
lengthOK : ∀ k → plus (step k) twoSites ≡ step (step (step k))
lengthOK k rewrite count k twoSites | count k (step end) | count k end | zero k = refl

Probe : Rule → Color → Set
Probe r k = Accept r (bit k) (yPlan (step (r Y)))
rejectY : ∀ r → Not (Probe r Y)
rejectY r = bad r (bit Y) (step (r Y)) twoSites (lengthOK (r Y))
  (pick apex (both unit (pick (old apex) (both (both unit unit) unit))))
acceptN : ∀ r → Probe r N
acceptN r = good r (bit N) (step (r Y)) twoSites (lengthOK (r Y)) noY noN where
  noY : Not (Full (bit N) twoSites)
  noY (pick apex (both _ (pick apex (both (both _ ()) _))))
  noY (pick apex (both _ (pick (old i) (both (both _ ()) _))))
  noY (pick (old i) (both _ (pick apex (both (both _ ()) _))))
  noY (pick (old apex) (both _ (pick (old apex) (both (both _ ()) _))))
  noN : NoN r (bit N)
  noN = Insert.safe (Edge (add empty (λ ()) ) N) All (boundary r N)
    (λ { (pick apex (both _ (pick apex (both (both _ ()) _)))) })
    (λ { (pick apex (both _ (pick apex (both (both _ ()) _)))) })

separatePair : ∀ r k l → Future r (bit k) (bit l) → k ≡ l
separatePair r Y Y eq = refl
separatePair r N N eq = refl
separatePair r N Y eq with rejectY r (fst (eq _ (yPlan (step (r Y)))) (acceptN r))
... | ()
separatePair r Y N eq with rejectY r (snd (eq _ (yPlan (step (r Y)))) (acceptN r))
... | ()

PairFutures : ∀ {n} → Rule → Graph n → Graph n → Set
PairFutures {n} r g h = ∀ (i j : Site n) ne → Future r (bit (contact g i j ne)) (bit (contact h i j ne))
recoverPairs : ∀ {n} r (g h : Graph n) → PairFutures r g h →
  ∀ i j ne → contact g i j ne ≡ contact h i j ne
recoverPairs r g h eq i j ne = separatePair r _ _ (eq i j ne)

-- Conversely, identical pair colors give identical pair futures. No
-- quotient of functions or equality of proof objects is needed.
SameContacts : ∀ {n} → Graph n → Graph n → Set
SameContacts {n} g h = ∀ (i j : Site n) ne → contact g i j ne ≡ contact h i j ne
observePairs : ∀ {n} r (g h : Graph n) → SameContacts g h → PairFutures r g h
observePairs r g h agree i j ne = identical _ _ (agree i j ne) where
  identical : ∀ u v → u ≡ v → Future r (bit u) (bit v)
  identical u .u refl t p = both (λ a → a) (λ a → a)

-- Any description that can answer the single probe on each restriction
-- must preserve every contact. This is not a storage-size lower bound.
probeExact : ∀ r u v → Both (Probe r u → Probe r v) (Probe r v → Probe r u) → u ≡ v
probeExact r Y Y _ = refl
probeExact r N N _ = refl
probeExact r Y N e with rejectY r (snd e (acceptN r))
... | ()
probeExact r N Y e with rejectY r (fst e (acceptN r))
... | ()

faithful : ∀ {n} {D : Set} r (describe : Graph n → D)
  (test : D → (i j : Site n) → Not (i ≡ j) → Set) →
  (∀ g i j ne → Both (Probe r (contact g i j ne) → test (describe g) i j ne)
    (test (describe g) i j ne → Probe r (contact g i j ne))) →
  ∀ g h → describe g ≡ describe h → SameContacts g h
faithful r describe test exact g h e i j ne = probeExact r _ _ (both
  (λ a → snd (exact h i j ne) (move e (fst (exact g i j ne) a)))
  (λ a → snd (exact g i j ne) (back e (fst (exact h i j ne) a)))) where
  move : ∀ {u v} → u ≡ v → test u i j ne → test v i j ne
  move refl a = a
  back : ∀ {u v} → u ≡ v → test v i j ne → test u i j ne
  back refl a = a
