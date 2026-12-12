{-# OPTIONS --cubical --safe #-}
module ForecastExamples where
open import Forecast
open Both
open import PathRestrictions using (one; two; threeSites; four; three; row; pair; third)
open import SaturationExamples using (pentagon; pentagonSaturated)

-- Reduce finite clique tests. If a claimed absence is false, unit will not
-- have the required type. No external decision procedure is used.
Absent : ∀ {A} → Dec A → Set
Absent (yes _) = Void
Absent (no _) = Unit
reject : ∀ {A} (d : Dec A) → Absent d → Not A
reject (yes _) ()
reject (no f) _ = f

five : Rule
five _ = two
start : Color → Graph two
start c = add (add empty (λ ())) (λ _ → c)

-- An empty layer transfers to any graph of the same order.
emptyLayer : ∀ c k s → Absent (cliqueDec (start c) k (step s) All (λ _ → yes unit)) →
  Compare.Layer (start c) (start (opp c)) k s
emptyLayer c k s absent P q with reject (cliqueDec (start c) k (step s) All (λ _ → yes unit)) absent
  (Insert.mapP (Edge (start c) k) All (step s) {P} {All} (λ _ _ → unit) q)
... | ()

-- Both graphs have the same (empty) order-four and order-three layers.
sameLayers : ∀ c → Compare.Know (start c) (start (opp c)) five two
sameLayers Y Y = layers (emptyLayer Y Y threeSites unit) (layers (emptyLayer Y Y two unit) trivial)
sameLayers Y N = layers (emptyLayer Y N threeSites unit) (layers (emptyLayer Y N two unit) trivial)
sameLayers N Y = layers (emptyLayer N Y threeSites unit) (layers (emptyLayer N Y two unit) trivial)
sameLayers N N = layers (emptyLayer N N threeSites unit) (layers (emptyLayer N N two unit) trivial)

legalStart : ∀ c → Legal five (start c)
legalStart Y Y = reject (cliqueDec (start Y) Y (step four) All (λ _ → yes unit)) unit
legalStart Y N = reject (cliqueDec (start Y) N (step four) All (λ _ → yes unit)) unit
legalStart N Y = reject (cliqueDec (start N) Y (step four) All (λ _ → yes unit)) unit
legalStart N N = reject (cliqueDec (start N) N (step four) All (λ _ → yes unit)) unit

agreeTwo : ∀ c (p : Plan two two) → Accept five (start (opp c)) p → Accept five (start c) p
agreeTwo c p = predict five (start c) (start (opp c)) p (legalStart c) (sameLayers c)

probe : Plan two threeSites
probe = next (λ _ → Y) (next (λ _ → Y) (next (λ _ → Y) done))
endGraph : Color → Graph (step four)
endGraph c = add (add (add (start c) (λ _ → Y)) (λ _ → Y)) (λ _ → Y)

allowed : Accept five (start N) probe
allowed Y = reject (cliqueDec (endGraph N) Y (step four) All (λ _ → yes unit)) unit
allowed N = reject (cliqueDec (endGraph N) N (step four) All (λ _ → yes unit)) unit

forbidden : Not (Accept five (start Y) probe)
forbidden legal = legal Y (pick apex (both unit
  (pick (old apex) (both (both unit unit)
  (pick (old (old apex)) (both (both (both unit unit) unit)
  (pick (old (old (old apex))) (both (both (both (both unit unit) unit) unit)
  (pick (old (old (old (old apex)))) (both (both (both (both (both unit unit) unit) unit) unit) unit))))))))))

separate : Not (Future five (start N) (start Y))
separate eq = forbidden (fst (eq threeSites probe) allowed)

-- For fixed labels, equality of all future tests is weaker than recovery
-- of the graph. All saturated graphs of the same order have the same future.
realize : ∀ {n t} r (g : Graph n) (p : Plan n t) → Accept r g p → E t r g
realize r g done legal = legal
realize r g (next x p) legal = pick x (realize r (add g x) p legal)

terminal : ∀ {n} r (g h : Graph n) → Saturated r g → Saturated r h → Future r g h
terminal r g h sg sh .end done = both (λ _ → fst sh) (λ _ → fst sg)
terminal r g h sg sh .(step t) p@(next {t} x rest) = both forwardImpossible backImpossible where
  forwardImpossible : Accept r g p → Accept r h p
  forwardImpossible a with stops t r g sg (realize r g p a)
  ... | ()
  backImpossible : Accept r h p → Accept r g p
  backImpossible a with stops t r h sh (realize r h p a)
  ... | ()

open import PathRestrictions using (a; b; c; d)

-- Exchange the last two positions of the Y pentagon: a-b-c-e-d-a.
otherFourth : Row threeSites
otherFourth (old (old _)) = Y
otherFourth (old apex) = N
otherFourth apex = N
other : Graph (step four)
other = add (add (add pair third) otherFourth) (row N N Y Y)

otherLegal : Legal three other
otherLegal Y = reject (cliqueDec other Y threeSites All (λ _ → yes unit)) unit
otherLegal N = reject (cliqueDec other N threeSites All (λ _ → yes unit)) unit

module Second = Criterion three other
otherBlocks : Second.Blocked
otherBlocks x m with sameDec N (x apex)
... | no out = pick (old c) (both cn (pick (old d) (both (both dn unit) unit))) where
  ey = opposite N (x apex) out
  cn : same N (x (old c))
  cn = opposite Y (x (old c)) λ cy → fst m
    (pick apex (both ey (pick (old c) (both (both cy unit) unit))))
  dn : same N (x (old d))
  dn = opposite Y (x (old d)) λ dy → fst m
    (pick apex (both ey (pick (old d) (both (both dy unit) unit))))
... | yes en with sameDec N (x (old a))
...   | yes an = pick apex (both en (pick (old a) (both (both an unit) unit)))
...   | no out = pick apex (both en (pick (old b) (both (both bn unit) unit))) where
  ay = opposite N (x (old a)) out
  bn : same N (x (old b))
  bn = opposite Y (x (old b)) λ by → fst m
    (pick (old a) (both ay (pick (old b) (both (both by unit) unit))))

sameFuture : Future three pentagon other
sameFuture = terminal three pentagon other pentagonSaturated (Second.sufficientBlock otherLegal otherBlocks)

differentPair : Both (Edge pentagon Y apex (old a)) (Not (Edge other Y apex (old a)))
differentPair = both unit (λ ())
