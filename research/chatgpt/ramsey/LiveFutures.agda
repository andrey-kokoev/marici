{-# OPTIONS --cubical --safe #-}
module LiveFutures where
open import PairObservation
open Both
open import PathRestrictions using (one; two; threeSites; four; three; a; b; c; d; pair; third; fourth; path; row; legalPath; miss; ab; ac; ad; bc; bd; cd)
open import ForecastExamples using (reject)

-- Same labels. First Y path a-b-c-d, second Y path a-c-b-d.
leftParent = add pair third
rightParent = add (bit N) (λ _ → Y)
rightRow : Row threeSites
rightRow apex = N
rightRow (old apex) = Y
rightRow (old (old _)) = N
otherPath = add rightParent rightRow

legalOther : Legal three otherPath
legalOther Y = reject (cliqueDec otherPath Y threeSites All (λ _ → yes unit)) unit
legalOther N = reject (cliqueDec otherPath N threeSites All (λ _ → yes unit)) unit

-- Use the path in either order. The edge premises force the unique row.
module PathTest (g : Graph four) (i j k l : Site four)
  (ij : Edge g Y i j) (jk : Edge g Y j k) (kl : Edge g Y k l)
  (ik : Edge g N i k) (il : Edge g N i l) (jl : Edge g N j l)
  (x : Row four) (pass : Pass three g x) where
  ban : ∀ t u v → Edge g t u v → same t (x u) → Not (same t (x v))
  ban t u v e p q = pass t (pick u (both p (pick v (both (both q e) unit))))
  iy : same Y (x i)
  iy = opposite N (x i) λ ni → ban Y k l kl
    (opposite N (x k) (ban N i k ik ni)) (opposite N (x l) (ban N i l il ni))
  jn = opposite Y (x j) (ban Y i j ij iy)
  ly = opposite N (x l) (ban N j l jl jn)
  kn = opposite Y (x k) (λ ky → ban Y k l kl ky ly)

patternRow = row Y N N Y
ForcedRow : Row four → Set
ForcedRow x = ∀ i → same (patternRow i) (x i)
leftOnly : ∀ x → Pass three path x → ForcedRow x
leftOnly x p = result where
  module T = PathTest path a b c d unit unit unit unit unit unit x p
  result : ForcedRow x
  result a = T.iy
  result b = T.jn
  result c = T.kn
  result d = T.ly
rightOnly : ∀ x → Pass three otherPath x → ForcedRow x
rightOnly x p = result where
  module T = PathTest otherPath a c b d unit unit unit unit unit unit x p
  result : ForcedRow x
  result a = T.iy
  result b = T.kn
  result c = T.jn
  result d = T.ly

leftOK : Pass three path patternRow
leftOK Y = reject (cliqueDec path Y two (λ i → same Y (patternRow i)) (λ i → sameDec Y (patternRow i))) unit
leftOK N = reject (cliqueDec path N two (λ i → same N (patternRow i)) (λ i → sameDec N (patternRow i))) unit
rightOK : Pass three otherPath patternRow
rightOK Y = reject (cliqueDec otherPath Y two (λ i → same Y (patternRow i)) (λ i → sameDec Y (patternRow i))) unit
rightOK N = reject (cliqueDec otherPath N two (λ i → same N (patternRow i)) (λ i → sameDec N (patternRow i))) unit

leftLive : E one three path
leftLive = pick patternRow (admit {r = three} {path} {patternRow} legalPath leftOK)
rightLive : E one three otherPath
rightLive = pick patternRow (admit {r = three} {otherPath} {patternRow} legalOther rightOK)

transferRow : ∀ g x → ForcedRow x → Pass three g patternRow → Pass three g x
transferRow g x f ok t q = ok t (Insert.mapP (Edge g t) All two
  {λ i → same t (x i)} {λ i → same t (patternRow i)}
  (λ i p → agree t (patternRow i) (x i) (f i) p) q) where
  agree : ∀ t u v → same u v → same t v → same t u
  agree t Y Y _ p = p
  agree t N N _ p = p
  agree t Y N ()
  agree t N Y ()

-- Two new sites would have identical contacts to the old sites. Either
-- color between them completes a triangle (at a for Y, at b for N).
Only : Graph four → Set
Only g = ∀ x → Pass three g x → ForcedRow x
noTwo : ∀ g → Only g → ∀ x y → Not (Legal three (add (add g x) y))
noTwo g only x y legal = clash (y apex) (λ t p → p) where
  first = only x (necessary {r = three} {g} {x} (restrictLegal {r = three} {add g x} {y} legal))
  second = only (λ i → y (old i)) λ t q → necessary {r = three} {add g x} {y} legal t
    (liftClique {R = Edge g t} {S = Edge (add g x) t} old (λ _ _ e → e) two
      {λ i → same t (y (old i))} {λ i → same t (y i)} (λ _ p → p) q)
  clash : ∀ v → (∀ t → same t v → same t (y apex)) → Void
  clash Y h = necessary {r = three} {add g x} {y} legal Y
    (pick apex (both (h Y unit) (pick (old a) (both (both (second a) (first a)) unit))))
  clash N h = necessary {r = three} {add g x} {y} legal N
    (pick apex (both (h N unit) (pick (old b) (both (both (second b) (first b)) unit))))

simulate : ∀ g h → Only g → Legal three h → Pass three h patternRow →
  ∀ t (p : Plan four t) → Accept three g p → Accept three h p
simulate g h only legal ok .end done _ = legal
simulate g h only legal ok .one (next x done) child = admit {r = three} {h} {x} legal
  (transferRow h x (only x (necessary {r = three} {g} {x} child)) ok)
simulate g h only legal ok _ (next x (next y p)) child with noTwo g only x y
    (prefix three (add (add g x) y) p child)
... | ()

liveFuture : Future three path otherPath
liveFuture t p = both (simulate path otherPath leftOnly legalOther rightOK t p)
  (simulate otherPath path rightOnly legalPath leftOK t p)

-- Remove d from both graphs. Reinsert d with the same row in both.
-- Only the second graph now has an N triangle on a,b,d.
distinctParents : Not (Future three leftParent rightParent)
distinctParents eq = fst (eq one (next fourth done)) legalPath N
  (pick d (both unit (pick a (both (both unit unit)
    (pick b (both (both (both unit unit) unit) unit))))))
