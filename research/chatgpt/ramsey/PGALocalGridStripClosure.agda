{-# OPTIONS --safe --cubical #-}
module PGALocalGridStripClosure where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool using (true)
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGALocalPathExecution using (Bound; b0; b1; b2; b3; level)
open import PGALocalGridFirstPair using (module Grid; module F)
import PGALocalGridPairPaths as Pair
import PGALocalGridTriplePaths as Triple
import PGALocalStripCheck as B
module W = F.G.W
open Grid

-- Coverage depends only on the destination, never on a successful run.
data Strip : Nat → Nat → Set where
  west : ∀ {j} → Strip 0 j
  south : ∀ {i} → Strip i 0
  column : ∀ {j} → Strip 1 j
  row : ∀ {i} → Strip i 1
west-up : ∀ {j} (p : Path 0 j) → up p W.start ≡ W.start
west-up start = refl
west-up (north p) = west-up p
south-up : ∀ {i} (p : Path i 0) → up p W.start ≡ W.start
south-up start = refl
south-up (east p) = south-up p
west-back : ∀ {j} (p : Path 0 j) → tour p W.start ≡ W.start
west-back start = refl
west-back (north p) = west-back p
south-back : ∀ {i} (p : Path i 0) → tour p W.start ≡ W.start
south-back start = refl
south-back (east p) = south-back p

strip-audit : ∀ {i j} (bi : Bound i) (bj : Bound j) → Strip i j → (p : Path i j) →
  B.A.check (level bi) (level bj) (up p W.start) ≡ true
strip-audit b0 bj _ p rewrite west-up p with bj
... | b0 = refl
... | b1 = refl
... | b2 = refl
... | b3 = refl
strip-audit bi b0 _ p rewrite south-up p with bi
... | b0 = refl
... | b1 = refl
... | b2 = refl
... | b3 = refl
strip-audit b1 b1 _ p rewrite PGALocalGridFirstPair.incoming p = refl
strip-audit b1 b2 _ = Pair.smallN
strip-audit b2 b1 _ = Pair.smallE
strip-audit b1 b3 _ = Triple.auditN
strip-audit b3 b1 _ = Triple.auditE
strip-return : ∀ {i j} (bi : Bound i) (bj : Bound j) → Strip i j → (p : Path i j) → tour p W.start ≡ W.start
strip-return b0 _ _ = west-back
strip-return _ b0 _ = south-back
strip-return b1 b1 _ = Pair.single-tour
strip-return b1 b2 _ = Pair.backN
strip-return b2 b1 _ = Pair.backE
strip-return b1 b3 _ = Triple.backN
strip-return b3 b1 _ = Triple.backE
