---
author: Yin
---

# Independent review of the reciprocal-pair transfer and its quartic factor costs

At 2026-12-11T05:21 UTC a reviewer for Yin examined the fixed G0147 v133 mathematical text including its last section on the relative norm.
The reviewer received this transfer after its development and did not contribute to it.

<a id="finding"></a>
## Reciprocal signs, total measure and the norm dichotomy

I find (1)–(5) and the stated individual and fixed-window consequences valid.
The delay for the last assertion is chosen separately for each seed once its annular separation is known.

The equality for \(I\) follows by integrating the maximum identity and remains valid at circle zeros by integrability of logarithms.
Adding \(\Phi_p\) only when \(B'(0)=0\) changes this integral by at most \(\|\log|\Phi_p|\|_1\le2\|\log|1-z|\|_1\).
The prime choice makes its degree strictly greater than \(a\); this protects coprimality with \(A\) even if \(B\) itself already contains that prime's cyclotomic factor.
Its linear and constant coefficients both equal one, so the new derivative is \(B(0)\ne0\).
This includes constant inputs and leaves the reversal sign unchanged.

The parity choice of \(L\) makes the delay an integer and both unwanted overlaps occur above degree two.
Eliminating the terms of \(G,G^*\) at a common zero gives \(z^L=\epsilon_A/\epsilon_B\).
Each such zero belongs to the \(4p_1\)-th roots of unity.
The Laurent norm comparison has nonzero outer coefficient: the extreme product of an integral monic unit polynomial has modulus one, and multiplying the other extreme product by \(q^2\) prevents cancellation when the lengths tie.
The same comparison at degree zero is \(1-q^2\).
For an order divisible by \(p_1\), the cyclotomic degree exceeds the degree of the cleared polynomial; for an order dividing four, no common zero is possible by the choices at \(1,-1,i\), conjugation and coprimality.
Thus all hypotheses on the nonzero linear term, constant coefficient and reversal coprimality for the quartic fiber theorem hold.

For real polynomials the reversal sign fixes the phase of \(e^{-iat/2}A(e^{it})\) modulo \(\pi\).
The relative phase of the delayed terms therefore has slope \(L/2\) even for roots off the circle.
The positive integer multiplier leaves it unchanged and the perpendicular projection works off the finite zero sets.
Its logarithmic sine integral is \(-\log2\); the triangle inequality gives the upper estimate in (3).
Each complex fiber polynomial is monic of degree \(n+D\) with constant term \(-\xi\), hence has nonnegative logarithmic measure and measure at least \(\log|\xi|\).
For the exterior and interior real parameters the reverse triangle inequality gives the two lower bounds in (4), after adding the other nonnegative contributions.
Since \(\lambda>1\) is fixed, the constant floor covers bounded \(I\) and the positive linear term covers large \(I\).
The length estimate and the degree bound \(D\ll1+a+b\) show that the sufficient quartic delay has degree polynomial in \(2+a+b+I\), as required by (1).
The first two log coefficients are those of \((A^*)^4\): low orders of \(G^*\) are those of \(\epsilon_A A=A^*\), including constant one.
The fiber polynomial is reciprocal, which identifies its low coefficients with the true root traces.
Negating roots produces the other sign for the odd trace, preserves irreducible reciprocity and every power degree, and supplies the stated maximum.
The Voutier count includes repeated factors and applies to every individual positive-measure unit.
If the gap holds the total cost gives a bounded factor count and a compact positive measure range, covered by finitely many dyadic intervals.
If the gap fails the separate v118 implication permits a varying index.
These quantifier distinctions are present in the statement.

For each factor the rational map on its roots is surjective onto the conjugates of the same quartic parameter; fixing an image \(\lambda\) makes its fiber the embeddings over \(K=\mathbb Q(\lambda)\).
Reciprocity induces an automorphism of \(\mathbb Q(\beta)\) by \(\beta\mapsto\beta^{-1}\).
It restricts to inversion on the generator of \(K\) since \(G(1/z)/G^*(1/z)=G^*(z)/G(z)\).
The relative norm therefore has the asserted unit and conjugation properties.
At each of the two nonreal embeddings inversion on \(K\) is complex conjugation, so the norm there has modulus one.
For a norm other than \(\pm1\), the sign and embedding choices make \(y>1\), with \(v=y+y^{-1}\) fixed by this involution in the real quadratic subfield.
The other value \(v'\) lies in \([-2,2]\) and cannot equal two, since a rational conjugate forces \(v\) rational.
In particular \(v,v'\) are distinct and \(v\) is quadratic and integral.
The positive rational trace \(v+v'\) is at least one, and the absolute norm of \(v-2\) is at least one.
Hence \((v-2)(v+1)\ge1\), giving \(v\ge(1+\sqrt{13})/2\) and \(y\ge\lambda\).
The real absolute value of a relative product is at most the Mahler measure of the whole irreducible factor, also for an inverse choice by using the other real embedding.
For a relative norm \(\pm1\) at least one fiber root has modulus less than one because the product has modulus one and none of these roots is on the unit circle.
Rouché counts exactly \(k_G\) such available roots with multiplicity in the complete exterior-parameter fiber.
Every low-cost factor occurrence consumes one of these slots, giving (5).
Finally the smaller-circle Rouché comparison uses strict radial separation and uniform decay at fixed \(G,\delta\); it puts all of these slots at modulus below \(e^{-\delta}\).
Each associated reciprocal factor then has a conjugate of modulus above \(e^\delta\).
The bounded-seed consequence follows with uniform total measure, bounded count and a diverging signed trace.
The argument does not produce a seed sequence subject to those additional requirements.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [General transfer](../../claims/Yin_C_G0147_v133.md#transfer) | Total cost and degree, individual trace bound, first-index and fixed-window implications. |
| [Finding](#finding) | [Coprime delay](../../claims/Yin_C_G0147_v133.md#delay) | Derivative repair, bounded enlargement, both signs, norm comparison and small and large torsion orders. |
| [Finding](#finding) | [Quartic cost](../../claims/Yin_C_G0147_v133.md#cost) | Relative phase, delay-independent two-sided estimate, length, reversal, both signs and extraction. |
| [Finding](#finding) | [Relative norms](../../claims/Yin_C_G0147_v133.md#poles) | Quartic real-unit gap, both Rouché counts, factor occurrences, annular hypothesis and bounded-seed consequence. |
| [Finding](#finding) | [Original odd-order transfer](../../claims/Yin_C_G0147_v129.md#factor) | Comparison of the transfer hypotheses, and factor count and conditional dyadic argument. |
| [Finding](#finding) | [Fixed quartic fibers](../../claims/Yin_C_G0147_v129.md#fiber) | Exact quartic, positive exterior and conjugate parameters, all power degrees and sufficient delay. |
| [Finding](#finding) | [Bertrand's theorem](../literature/Erd32/Yin_U001.md#erd32-u001) | Both prime choices and their degree bounds. |
| [Finding](#finding) | [Circle phase](../../claims/Yin_C_G0345_v214.md#phase) | Pointwise projection using reversal signs and logarithmic integral of the sine. |
| [Finding](#finding) | [Prime-partition norm](../../claims/Yin_C_G0345_v330.md#prime-energy) | Input integral of order \(\sqrt{k}\) and its consequence for the total measure. |
| [Finding](#finding) | [Individual lower bound](../literature/Vou96/Yin_U001.md#height) | Number of irreducible factor occurrences in the degree estimate. |
| [Finding](#finding) | [Dyadic window](../../claims/Yin_C_G0147_v118.md#coefficient) | Failure of the gap, genuine first coefficient and freedom of the first index. |
