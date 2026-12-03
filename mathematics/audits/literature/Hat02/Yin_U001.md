---
author: Yin
---

<a id="hat02-u001"></a>
# The homology exact sequence of a mapping torus

<a id="mapping-torus"></a>
## The two attaching maps

For continuous maps \(f,g:X\to Y\), Example 2.48 attaches the ends of \(X\times[0,1]\) to \(Y\) by \(f\) and \(g\), giving a space \(Z\).
For \(Y=X\) and \(f=\operatorname{id}\), this gives the mapping torus \(T_g\), represented in Hatcher's convention as \((X\times[0,1])/((x,0)\sim(g(x),1))\).
For a homeomorphism the other interval orientation exchanges \(g\) with \(g^{-1}\). [Inspected edition](readme.md#edition) · [Example 2.48, p. 151](../../../literature/pdf/Hat02--author-electronic.pdf#page=160)

<a id="wang"></a>
## The degree-by-degree exact sequence

Hatcher's sequence \((*)\) in Example 2.48 has consecutive terms
\[
 H_i(X)\xrightarrow{\,f_*-g_*\,}H_i(Y)\longrightarrow H_i(Z)
 \longrightarrow H_{i-1}(X)\xrightarrow{\,f_*-g_*\,}H_{i-1}(Y).
\]
The proof uses the homology exact sequence of a pair and the quotient obtained by gluing the cylinder ends.
With \(f=\operatorname{id}\) this gives an injection of \(\operatorname{coker}(1-g_*|H_i(X))\) into \(H_i(T_g)\) and identifies its quotient with \(\ker(1-g_*|H_{i-1}(X))\).
For integral torsion-free fiber homology of finite rank, the kernel on the right is free abelian, so the entire torsion subgroup comes from the cokernel.
With coefficients in a field, the dimensions of the cokernel and the kernel add.
The proof by the pair sequence works over those coefficients by the coefficient-homology constructions in the same section.
For an automorphism, \(1-g_*^{-1}=-g_*^{-1}(1-g_*)\) gives the same kernel and isomorphic cokernel under either mapping-torus convention.
The inspection covers Example 2.48's construction and exact-sequence derivation, its split integral example, and this use of coefficient homology. [Example 2.48, pp. 151–152](../../../literature/pdf/Hat02--author-electronic.pdf#page=160) · [Coefficients, pp. 153–155](../../../literature/pdf/Hat02--author-electronic.pdf#page=162)
