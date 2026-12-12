{-# OPTIONS --safe --cubical #-}
module PGAHingeFiltrationCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PGAObservedGrid using (one; two; three; four)
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAHingeFiltration as H

module F = H.Frame Ref.chart M.p M.q true
-- Finite audits of cells, not a list of paths or assumptions on moves.
audit : ∀ i j → F.Check i j
audit one one = refl
audit one two = refl
audit one three = refl
audit one four = refl
audit two one = refl
audit two two = refl
audit two three = refl
audit two four = refl
audit three one = refl
audit three two = refl
audit three three = refl
audit three four = refl
audit four one = refl
audit four two = refl
audit four three = refl
audit four four = refl
readable : ∀ i j → F.Faithful i j
readable one one = refl
readable one two = refl
readable one three = refl
readable one four = refl
readable two one = refl
readable two two = refl
readable two three = refl
readable two four = refl
readable three one = refl
readable three two = refl
readable three three = refl
readable three four = refl
readable four one = refl
readable four two = refl
readable four three = refl
readable four four = refl
module Proof = F.Actual audit readable refl
open Proof using (module Exec; twice) renaming (audit to every) public
