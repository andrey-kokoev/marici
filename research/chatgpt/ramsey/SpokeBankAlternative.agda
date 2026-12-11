{-# OPTIONS --cubical --safe #-}
module SpokeBankAlternative where

import SpokeBankPath as B
import ConeHistoryEight as H
import MarkedChain as K
open import Agda.Builtin.Nat using (Nat; _+_)
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality

data Fresh : Set where end mid far : Fresh
data Bank : Set where old : B.Rim → Bank; new : Fresh → Bank

-- Sole fresh blue contact of each retained rim site.
contact : B.Rim → Fresh
contact B.cs = end
contact B.ce = end
contact B.cw = mid
contact B.se = far
contact B.sw = far

different : Fresh → Fresh → Bool
different end end = false
different mid mid = false
different far far = false
different _ _ = true

red : Bank → Bank → Bool
red (old i) (old j) = H.red (B.site i) (B.site j)
red (old i) (new j) = different (contact i) j
red (new j) (old i) = different (contact i) j
red (new end) (new far) = true
red (new far) (new end) = true
red (new _) (new _) = false

sites = old B.cs ∷ old B.ce ∷ old B.cw ∷ old B.se ∷ old B.sw ∷ new end ∷ new mid ∷ new far ∷ []
pack : Bank → List Bank → Nat
pack i [] = 0
pack i (j ∷ js) = B.bit (red i j) + (r + r) where r = pack i js

-- Blue triangles would complete a blue tetrahedron with the pivot.
map : {A D : Set} → (A → D) → List A → List D
map f [] = []
map f (a ∷ as) = f a ∷ map f as
legal : K.stage 8 4 3 (map (λ i → pack i sites) sites) ≡ true
legal = refl

-- The opposite rim spokes are red-linked. Their common blue quota is
-- already spent on four distinct seed vertices, before the fresh path.
open import PentagonForwardMark using (north; south; east; west)
seedContacts = H.s north ∷ H.s south ∷ H.c north ∷ H.c south ∷ []
profile : H.Vertex → List Bool
profile i = map (H.red i) seedContacts
blues = false ∷ false ∷ false ∷ false ∷ []
eastProfile : profile (H.s east) ≡ blues
eastProfile = refl
westProfile : profile (H.s west) ≡ blues
westProfile = refl
spokePair : H.red (H.s east) (H.s west) ≡ true
spokePair = refl
extraEast : red (old B.se) (new far) ≡ false
extraEast = refl
extraWest : red (old B.sw) (new far) ≡ false
extraWest = refl
