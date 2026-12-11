{-# OPTIONS --cubical --safe #-}
module SpokeBankPath where

open import ConeHistoryEight using (Vertex; red; c; s)
open import PentagonForwardMark using (north; east; south; west)
open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; _+_)
open import Agda.Builtin.Equality
open import AbstractConeExtension using (Void)

-- The retained blue bank is a pentagon in this cyclic order.
data Rim : Set where ce cw se cs sw : Rim
site : Rim → Vertex
site ce = c east
site cw = c west
site se = s east
site cs = c south
site sw = s west
bit : Bool → Nat
bit true = 1
bit false = 0
redAt : Rim → Rim → Nat
redAt i j = bit (red (site i) (site j))
-- No loops: count red among the four OTHER sites. The rest are blue.
redDegree : Rim → Nat
redDegree i = redAt i ce + redAt i cw + redAt i se + redAt i cs + redAt i sw
retained : ∀ i → redDegree i ≡ 2
retained ce = refl
retained cw = refl
retained se = refl
retained cs = refl
retained sw = refl

-- x is the sole fresh blue neighbor of the south corner. y,z are the others.
-- u,v,w indicate blue on xy,xz,yz. If yz is red then the south spoke,
-- south corner, y and z form a red tetrahedron.
data Endpoint : Bool → Bool → Bool → Set where
  viaY : Endpoint true false true
  viaZ : Endpoint false true true

-- Degree accounting: the fresh sites need three blue incidences each;
-- the five old sites supply one apiece. Each internal blue edge supplies two.
path : ∀ u v w → 5 + ((bit u + bit v + bit w) + (bit u + bit v + bit w)) ≡ 9 →
       (w ≡ false → Void) → Endpoint u v w
path false false true () no
path true true true () no
path false true true _ no = viaZ
path true false true _ no = viaY
path u v false eq no with no refl
... | ()
