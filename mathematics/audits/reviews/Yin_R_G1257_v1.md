---
author: Yin
---

# Review of cyclotomic resultant sampling for a fixed Laurent polynomial

At 2026-12-10T18:31 UTC the reviewer independently examined the four sections prepared for G0147 physical version 7, the critical-scale criterion from version 6 and the direct inputs listed below.
The reviewer had worked on residue degrees of unit radicals and had checked finite-field and circle estimates for other families.
The reviewer did not take part in developing this sampling argument or the new reciprocal example, and received the mathematical text without its development discussion.

<a id="finding"></a>
## The sampling criterion, singular logarithms and the two unit families

Möbius inversion for \(\varphi(m)/m\) gives the displayed total mass up to \(O(\log(2M)/M)\), also for real \(M\).
For each nonconstant character, summing first over the primitive roots and then over the divisors of \(a+bn\) produces the stated Ramanujan sum with inner weight \(\mu_{\rm M}(l)/l\).
The identity \(\sum_{l\le Y}\mu_{\rm M}(l)\lfloor Y/l\rfloor=1\) gives \(|\sum_{l\le Y}\mu_{\rm M}(l)/l|\le1/Y+\lfloor Y\rfloor/Y\le2\).
Thus the unweighted divisor density condition implies vanishing of all those character integrals.
Conversely the kernel of each nontrivial character has Haar measure zero even for a nonprimitive character, and its actual weighted mass counts exactly the divisors of \(a+bn\).
For their set \(E\), Cauchy–Schwarz gives \(|E|^2\le(\sum_E\varphi(m)/m)(\sum_{m\le M}m/\varphi(m))\).
The second factor is \(O(M)\) by the convergent squarefree Euler product, so weak convergence forces the unweighted condition, including exclusion of an infinite subsequence with \(a+bn=0\).
The divisor bound at arbitrarily small fixed exponent covers \(M\ge n^\epsilon\) whenever \(n\to\infty\).

For every conductor the absolute resultant is the product of the specialization values at the primitive roots.
The monomial normalization has absolute value one there.
When torus zeros occur, clearing a Bézout relation in the Laurent polynomial ring in \(Y\) over \(\mathbb Q(X)\) produces the nonzero univariate polynomial \(H\).
Integral real coefficients give \(|F^\#|=|F|\) on the torus, so \(|F|\) is bounded below there by a positive constant times \(|H(x)|\).
Factoring \(H\) gives the power-distance estimate away from its finitely many circle zeros, including when a factor of \(F\) depends only on \(X\).
At any exact torsion zero of \(H\) the sampled second coordinate belongs to a fixed finite set, and the nonvanishing assumption bounds all logarithms actually sampled there.
Its contribution to the normalized integral is \(O_F(1/M)\) since its primitive order is fixed.
Every other projected torsion point has distance \(\gg_F M^{-C_F}\) from the zero set after excluding exact coincidences, by rational angle separation at a torsion zero or by the fixed algebraic logarithmic-form estimate and \(|\xi^m-x^m|\le m|\xi-x|\).
Here all heights and degrees entering the logarithmic-form constant belong to the fixed set of zeros of \(H\).

The number of all \(m\)-th roots in a disk of radius \(t<1\) centered on the circle is \(O(mt+1)\), and the exact order restriction only decreases it.
Division by \(Mm\) and summation give a mass \(O_F(t+\log(2M)/M)\).
For \(0<d(x,Z)<\delta\) the layer integral carries a boundary term of size \(\log(1/\delta)\) times the disk mass at \(\delta\).
The integrated counting error above the minimum distance is \(O_F(\log^2(2M)/M)\) for fixed \(\delta\), leaving a limiting upper bound \(O_F(\delta\log(2/\delta))\).
The torus Haar law and the continuous graph law have uniform first marginal and thus the same limiting tail control, with exact projections of mass zero.
Truncation from below now proves both logarithmic convergences, since (1) forces \(n\to\infty\) and every fixed nonconstant character on the Haar graph integrates to zero eventually.
The zero-free case follows from continuity alone.
Integrality and nonvanishing give nonnegative log resultants, and the coefficient one-norm bounds each normalized term by \(\log^+\|F\|_1\).
The positive limiting average therefore forces a positive fraction of all conductor indices to carry the asserted linear-in-conductor return.

For an irreducible unit specialization the resultant at \(a=1\) equals the full norm in the original field from version 6.
It includes the terms from primes dividing the conductor as given by that version's place decomposition.
For \(d\asymp n\) and \(T_d=\sqrt{d\log(2d)}\), setting \(M=LT_d\) gives \(S_1(LT_d)/T_d\to Lm(F)/\zeta(2)>0\) in the stated positive-measure class.
The version 6 criterion requires a zero limit already at \(a=1\) for a sequence of units of vanishing measure.
The application checks the critical scale for this class of specializations and gives no uniform lower bound on the full collection of candidate units.

For the Selmer family the rational substitution \(Y=1+X\) in \(F^\#\) gives \(-(X^2+X+1)/(X(1+X))\).
A projected circle solution has \(x\) of order three and \(1+x\) of order six, so \(x^n=1+x\) is impossible for every \(n\).
Jensen in \(Y\) gives the indicated positive logarithmic measure, in agreement with the established limiting measure and irreducibility and power degrees at every \(n\ge3\).
For any \(n\equiv1\bmod\operatorname{lcm}(1,\ldots,H)\) the specialization takes value \(-1\) at every root of unity of order at most \(H\).
This gives genuinely zero initial log resultants along a diagonal sequence while preserving the positive limit on the larger scale.

For \(n=3^j\), reduction modulo two gives \(X^{2n}+X^n+1=\Phi_{3n}\), whose Frobenius orbit has size \(2n\) by the fixed order computation.
After division by \(z^n\) on the circle the polynomial is \(2\cos(n\theta)-9-4\cos\theta\), negative everywhere with absolute value between three and fifteen.
This gives the two Mahler bounds and the individual lower estimate \(\varphi(m)\log3\), also at \(m=1\).
The real and imaginary parts of the root equation give the displayed quadratic in \(c=\cos\theta\), whose leading coefficient is \(4(\cosh^2(s)/\cosh^2(ns)-\sinh^2(s)/\sinh^2(ns))>0\).
The upper endpoint strictly dominates the lower one, forcing \(2\cosh(ns)\le9+4\cosh s\), with equality only for angle zero.
The difference has positive derivative for \(s>0\) and exactly one positive zero, so the positive exterior root is the unique maximum-modulus root.
It follows that every power preserves degree by equal conjugate-fiber multiplicities.
The equality gives \(s_n\to0\), then \(ns_n\to\operatorname{arcosh}(13/2)\), with reciprocity controlling the smallest moduli as well.
At every unit point \(x\), the absolute value of the monic minimum of the \(k\)-th power is exactly \(\prod_{w^k=x}|P_n(w)|\), since every conjugate is retained once.
This yields the factor \(k\) in the logarithmic lower bound for every conductor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sampling criterion](../../claims/Yin_C_G0147_v7.md#sampling) | Normalization, both implications, zero character values and polynomial cutoff range. |
| [Finding](#finding) | [Limiting resultants](../../claims/Yin_C_G0147_v7.md#resultants) | Laurent elimination, two singular tail estimates, fixed torsion projections, density and original-degree critical scale. |
| [Finding](#finding) | [Selmer family](../../claims/Yin_C_G0147_v7.md#trinomial) | All-degree nonvanishing, limiting measure and growing exactly zero conductor prefixes. |
| [Finding](#finding) | [Reciprocal family](../../claims/Yin_C_G0147_v7.md#reciprocal) | Irreducibility, positive house, convexity, all power degrees and individual conductor estimates. |
| [Finding](#finding) | [Harmonic sum](../../claims/Yin_C_G0147_v6.md#harmonic) | Full original-field norm and weighting of its logarithm at \(a=1\). |
| [Finding](#finding) | [Place decomposition](../../claims/Yin_C_G0147_v6.md#places) | Inclusion of residue characteristics dividing the conductor. |
| [Finding](#finding) | [Critical scale](../../claims/Yin_C_G0147_v6.md#scale) | Quantifiers and normalization of the necessary vanishing condition for small units. |
| [Finding](#finding) | [Algebraic separation](../literature/Wus02/Yin_U001.md#wus02-u001) | Fixed nontorsion algebraic projection on the circle and its polynomial distance bound. |
| [Finding](#finding) | [Selmer irreducibility](../../claims/Yin_C_G0345_v191.md#algebraic) | Irreducibility and degree preservation for every positive power. |
| [Finding](#finding) | [Limiting trinomial measure](../../claims/Yin_C_G0345_v191.md#statement) | The positive integral \(c_*\) for the original minima. |
| [Finding](#finding) | [Order modulo a power of three](../../claims/Yin_C_G0905_v8.md#family) | The irreducible dyadic reduction \(\Phi_{3n}\). |
