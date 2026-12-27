---
author: Yin
---

# Critical radii in Cherry's second lecture

<a id="che09b-u001"></a>
## Closed-disc input and reading scope

On 27 December 2026 UTC the agent inspecting [ND26 §3.5](../ND26/Yin_U002.md#nd26-u002-finite) checked the [lecture edition](readme.md#edition) for Sheng Yin.
The inspection covered the field and convergence on pp. 4–6, the norm on pp. 14–15, the extremal indices on p. 17, division and preparation on pp. 21–25 and the proof on pp. 26–27.
The coordinating agent checked the rendered statements and the disputed steps on pp. 17 and 25–27 and reconstructed the examples below.
Printed and PDF numbers coincide.

Write \(g(w)=\sum_{j\ge0}c_j w^j\) over \(\mathbb C_\ell\), with \(|\ell|=\ell^{-1}\), \(c_0\ne0\) and \(|c_j|r^j\to0\) for the positive radius in question.
The least and greatest indices attaining \(\|g\|_r=\max_j|c_j|r^j\) are \(k(g,r)\) and \(K(g,r)\).
In the disc case of [Theorem 2.4.4](../../../literature/pdf/Che09b.pdf#page=25), the number of zeros with multiplicity is \(K(g,r)\), since the minimum index at zero is zero.
For the nonconstant series convergent on a larger open disc in [Theorem 2.5.1](../../../literature/pdf/Che09b.pdf#page=26), the required identity is
\[
 N(g,0,r)=\sum_{g(w)=0,\ |w|\le r}\log(r/|w|)
         =\log\|g\|_r-\log|c_0|.
\]
All sums count multiplicity.
A boundary zero contributes zero to this identity and still counts in \(K\).
The application to (3.11) in ND26 needs only radii in the value group strictly below one.

<a id="increment"></a>
## Contribution of the earlier zeros

The displayed increment of the counting function in the induction on [p. 27](../../../literature/pdf/Che09b.pdf#page=27) uses the number of zeros on the preceding critical circle.
It omits zeros strictly inside that circle.
Take
\[
 g(w)=(w-\ell^3)(w-\ell^2)(w-\ell),\qquad
 r'=\ell^{-2},\qquad r'<r<\ell^{-1}.
\]
The root \(\ell^3\) contributes \(\log(r/r')\) to \(N(g,0,r)-N(g,0,r')\).
The root \(\ell^2\) contributes a further \(\log(r/r')\) and \(\ell\) contributes nothing.
The displayed rule would give only \(\log(r/r')\).
In this case \(k(g,r')=1\) and \(K(g,r')=2\), as one also sees from the coefficient norms \(\ell^{-6},\ell^{-3},\ell^{-1},1\) in ascending degree.
In general, if the open annulus between the two circles is empty of zeros, each earlier zero contributes the increment once.
Thus the multiplier is the closed-disc count \(K(g,r')\).
The difference \(K(g,r')-k(g,r')\) counts only the zeros on the preceding circle.

The treatment of the first critical radius on p. 26 also needs an endpoint qualification.
For \(g(w)=w-\ell\), \(K(g,0)=0\) while \(K(g,|\ell|)=1\).
The norm and the logarithmic sum nevertheless extend continuously from the smaller radii at this endpoint.

<a id="isolation"></a>
## Isolating a critical radius

The preceding nonzero coefficient in the proof of [Proposition 2.3.1](../../../literature/pdf/Che09b.pdf#page=17) need not give the adjacent critical radius.
Over \(\mathbb C_2\) take \(g(w)=2+8w+w^2+w^3\).
At radius one the two maximizing indices are \(2,3\).
Comparison of indices one and two gives the lower radius \(1/8\).
However at \(r=2^{-1/2}\) the four weighted norms are \(1/2,r/8,1/2,r^3\).
Indices zero and two maximize there, yielding a critical radius strictly between \(1/8\) and one.
For the disc series used here the tail is uniformly smaller than \(|c_0|\) on every radius up to the chosen \(r\) once the index is sufficiently large.
Only finitely many monomials can therefore maximize, and each two of different degrees with nonzero coefficients agree in modulus at at most one positive radius.

<a id="replacement"></a>
## Scope of the replacement

These checks identify gaps in the indicated proofs.
None of the examples contradicts the required closed-disc formulas.
The local application can use monic division as in [Lemma 2.4.1 on pp. 21–22](../../../literature/pdf/Che09b.pdf#page=21), followed by contraction to remove the tail above the greatest maximizing index.
This route does not use either argument about successive critical radii.
The [preparation alternative](../ND26/Yin_U002.md#nd26-u002-local-sources) uses an open disc and needs an extra step for the boundary.
The [direct proof](../../../claims/Yin_C_G0940_v1.md#statement) and [independent review](../../reviews/Yin_R_G2336_v1.md#finding) cover the stated closed-disc input and the estimate on ND26 p. 16.
No conclusion here concerns the other lectures or a more general annular formula.
