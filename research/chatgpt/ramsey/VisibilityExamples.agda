{-# OPTIONS --cubical --safe #-}
module VisibilityExamples where
open import VisibilityBound
open import LiveFutures using (otherPath; liveFuture; legalOther)
open import PathRestrictions using (three; threeSites; one; four; path; legalPath; row; a; b)
open import ForecastExamples using (reject)
open Both

-- Deletion alone cannot separate legal parents.
noGrowth : ∀ {n} r (g h : Graph n) → Legal r g → Legal r h → ∀ D → Budget.Agree r g h D end
noGrowth r g h lg lh D bound z m done = both
  (λ _ k q → lh k (Insert.mapP (Edge h k) All _ {Keep m} {All} (λ _ _ → unit) q))
  (λ _ k q → lg k (Insert.mapP (Edge g k) All _ {Keep m} {All} (λ _ _ → unit) q))
noGrowth r g h lg lh D bound () m (next x p)

module Paths = Budget three path otherPath
withoutRemoval : ∀ T → Paths.Agree end T
withoutRemoval = Paths.base liveFuture
withoutAddition : ∀ D → Paths.Agree D end
withoutAddition = noGrowth three path otherPath legalPath legalOther

-- Remove d. Its placeholder Y entry is ignored. Add a new site with
-- contacts N,N,Y to a,b,c. In the second graph the N pair ab survives.
mask : Mask four one
mask = omit (full threeSites)
x = row N N Y Y
plan : Plan four one
plan = next x done
pass : Clear three path mask plan
pass k = reject (cliqueDec (add path x) k threeSites (Keep (retain mask)) (keepDec (retain mask))) (check k) where
  check : ∀ t → ForecastExamples.Absent (cliqueDec (add path x) t threeSites (Keep (retain mask)) (keepDec (retain mask)))
  check Y = unit
  check N = unit
fail : Survives three otherPath mask plan
fail = pick N (pick apex (both unit (pick (old a) (both (both unit unit)
  (pick (old b) (both (both (both unit unit) unit) unit))))))

-- Exact threshold, not only an upper bound. The same test works with
-- any positive budgets. Both zero axes have agreement for all tests.
positive : ∀ D T → Paths.Separate (step D) (step T)
positive D T = pick one (pick one (both (up zeroLe) (both (up zeroLe)
  (pick mask (pick plan (first (both pass fail)))))))
strict : ∀ D T → Not (Paths.Agree (step D) (step T))
strict D T eq = Paths.excludes _ _ eq (positive D T)
