{-# OPTIONS --cubical --safe #-}
module VisibilityBound where
open import Visibility public
open Both

-- If the surviving Y clique order is below s, adding one site cannot
-- produce a surviving Y clique of order s+1. Conversely an all-Y row
-- extends every surviving Y clique. No N prohibition can arise from it.
YQ : ∀ {n d} → Graph n → Mask n d → Shape → Set
YQ g m s = Clique s (Keep m) (Edge g Y)
NoBlue : ∀ {n d} → Rule → Graph n → Mask n d → Set
NoBlue r g m = Not (Clique (step (boundary r N)) (Keep m) (Edge g N))

stepClear : ∀ {n d} (g : Graph n) (m : Mask n d) s → Not (YQ g m s) →
  Not (YQ (add g (λ _ → Y)) (retain m) (step s))
stepClear g m s none q with Insert.split (Edge g Y) All s (Keep (retain m)) q
... | Insert.left (pick i (both _ p)) = none (Insert.mapP (Edge g Y) All s
  {λ j → Both (Keep m j) (Edge g Y i j)} {Keep m} (λ _ → fst) p)
... | Insert.right (both _ p) = none (Insert.mapP (Edge g Y) All s
  {λ j → Both (Keep m j) Unit} {Keep m} (λ _ → fst) p)
stepBlue : ∀ {n d} r (g : Graph n) (m : Mask n d) → NoBlue r g m →
  NoBlue r (add g (λ _ → Y)) (retain m)
stepBlue r g m none q with Insert.split (Edge g N) (λ _ → Void) (boundary r N) (Keep (retain m)) q
... | Insert.left p = none p
... | Insert.right (both _ (pick i (both (both _ ()) _)))

probeClear : ∀ {n d} r (g : Graph n) (m : Mask n d) k s → plus k s ≡ step (boundary r Y) →
  Not (YQ g m s) → NoBlue r g m → Clear r g m (yPlan k)
probeClear r g m end ._ refl y b Y = y
probeClear r g m end ._ refl y b N = b
probeClear r g m (step k) s e y b = probeClear r (add g (λ _ → Y)) (retain m) k (step s) e
  (stepClear g m s y) (stepBlue r g m b)
probeHit : ∀ {n d} r (g : Graph n) (m : Mask n d) k s → plus k s ≡ step (boundary r Y) →
  YQ g m s → Survives r g m (yPlan k)
probeHit r g m end ._ refl q = pick Y q
probeHit r g m (step k) s e q = probeHit r (add g (λ _ → Y)) (retain m) k (step s) e
  (pick apex (both unit (liftClique {R = Edge g Y} {S = Edge (add g (λ _ → Y)) Y}
    old (λ _ _ p → p) s {Keep m} {λ i → Both (Keep (retain m) i) (Edge (add g (λ _ → Y)) Y apex i)}
    (λ _ p → both p unit) q)))

-- Intermediate observations: with a legal parent, an all-Y plan tests
-- for a surviving Y clique of order s, not only for a single pair.
layerTest : ∀ {n d} r (g : Graph n) (m : Mask n d) k s → Legal r g →
  plus k s ≡ step (boundary r Y) →
  Both (Clear r g m (yPlan k) → Not (YQ g m s)) (Not (YQ g m s) → Clear r g m (yPlan k))
layerTest r g m k s legal e = both
  (λ ok q → conflict r g m (yPlan k) ok (probeHit r g m k s e q))
  (λ none → probeClear r g m k s e none
    (λ q → legal N (Insert.mapP (Edge g N) All _ {Keep m} {All} (λ _ _ → unit) q)))

-- Construct a mask that retains exactly a specified pair.
blank : ∀ n → Mask n n
blank end = nil
blank (step n) = omit (blank n)
absent : ∀ n i → Not (Keep (blank n) i)
absent (step n) apex p = p
absent (step n) (old i) = absent n i
pred : Shape → Shape
pred end = end
pred (step n) = n
single : ∀ n (i : Site n) → Mask n (pred n)
single (step n) apex = retain (blank n)
single (step end) (old ())
single (step (step n)) (old i) = omit (single (step n) i)
here : ∀ n i → Keep (single n i) i
here (step n) apex = unit
here (step end) (old ())
here (step (step n)) (old i) = here (step n) i
only : ∀ n i j → Keep (single n i) j → i ≡ j
only (step n) apex apex _ = refl
only (step n) apex (old j) h with absent n j h
... | ()
only (step end) (old ())
only (step (step n)) (old i) apex ()
only (step (step n)) (old i) (old j) h = cong old (only (step n) i j h)

record Isolates {n d} (m : Mask n d) (i j : Site n) : Set where
  constructor isolate
  field left : Keep m i
        right : Keep m j
        closed : ∀ v → Keep m v → Choice (i ≡ v) (j ≡ v)
open Isolates
swap : ∀ {n d} {m : Mask n d} {i j} → Isolates m i j → Isolates m j i
swap h = isolate (right h) (left h) λ v k → flip (closed h v k) where
  flip : ∀ {A B} → Choice A B → Choice B A
  flip (first p) = second p
  flip (second p) = first p
lastPair : ∀ n i → Isolates (retain (single n i)) apex (old i)
lastPair n i = isolate unit (here n i) λ { apex _ → first refl ; (old j) h → second (cong old (only n i j h)) }
select : ∀ n (i j : Site n) → Not (i ≡ j) → Pick (Mask n (pred (pred n))) (λ m → Isolates m i j)
select (step n) apex apex ne with ne refl
... | ()
select (step n) apex (old j) ne = pick _ (lastPair n j)
select (step n) (old i) apex ne = pick _ (swap (lastPair n i))
select (step end) (old ()) (old j) ne
select (step (step end)) (old apex) (old apex) ne with ne refl
... | ()
select (step (step (step n))) (old i) (old j) ne with select (step (step n)) i j (λ p → ne (cong old p))
... | pick m h = pick (omit m) (isolate (left h) (right h) cases) where
  cases : ∀ v → Keep (omit m) v → Choice (old i ≡ v) (old j ≡ v)
  cases apex ()
  cases (old v) p with closed h v p
  ... | first e = first (cong old e)
  ... | second e = second (cong old e)

pairEdge : ∀ {n d} (g : Graph n) (m : Mask n d) i j → Isolates m i j → YQ g m twoSites → Edge g Y i j
pairEdge g m i j h (pick u (both a (pick v (both (both b e) _)))) with closed h u a | closed h v b
... | first refl | second refl = e
... | second refl | first refl = symmetric g Y j i e
... | first refl | first refl with loopless g Y i e
...   | ()
pairEdge g m i j h (pick u (both a (pick v (both (both b e) _)))) | second refl | second refl with loopless g Y j e
... | ()

-- Directional form: a Y pair in g absent from h gives an explicit witness.
reveal : ∀ {n} r (g h : Graph n) → Legal r h → ∀ i j → Edge g Y i j → Not (Edge h Y i j) →
  Budget.Separate r g h (pred (pred n)) (step (r Y))
reveal {n} r g h legal i j e miss with select n i j (λ { refl → loopless g Y i e })
... | pick m keep = pick _ (pick _ (both (idLe _) (both (idLe _) (pick m (pick (yPlan (step (r Y)))
    (second (both ok hit))))))) where
  ok = probeClear r h m (step (r Y)) twoSites (lengthOK (r Y))
    (λ q → miss (pairEdge h m i j keep q))
    (λ q → legal N (Insert.mapP (Edge h N) All _ {Keep m} {All} (λ _ _ → unit) q))
  hit = probeHit r g m (step (r Y)) twoSites (lengthOK (r Y))
    (pick i (both (left keep) (pick j (both (both (right keep) e) unit))))
