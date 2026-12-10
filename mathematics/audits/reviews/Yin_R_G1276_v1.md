---
author: Yin
---

# Review of Frobenius power separation on a common primitive orbit

On 2026-12-10T19:51 UTC I independently reviewed the completed six-section G0147 version 24 candidate and the stated interfaces of its sources.
I previously reviewed the harmonic norm estimate and developed the prime torsion profile used here for comparison.
I did not develop the separation theorem, the blocks of exponents, or the selection of a single powered minimum in the present candidate.

<a id="finding"></a>
## Orbitwise divisibility gives the asserted distances and the power selection works for all three weights

The full root list has logarithmic Mahler measure \(t\mu\) at exponent \(t\), with multiplicity even if powering lowers the field degree.
Distinct entries thus give distinct monic polynomials of the same degree.
Telescoping the congruences gives divisibility by \(p^{1+v_p(a)+j_i}\) for the difference with any later entry.
Each collision supplies a distinct cyclotomic factor in a difference of degree at most \(d-1\), bounding the totient weight of their union by \((d-1)C\).
At each noncollision the log absolute norm of the difference, divided by the cyclotomic degree, is at least \(\lambda_i\) by integrality of the nonzero quotient.
All individual values are nonzero by nontorsion.

Ordering the complex values by modulus makes their successive ratios belong to the closed unit disk.
After division by the pairwise maxima the Vandermonde modulus is the absolute value of a polynomial in these ratios.
Applying the one-variable maximum principle successively reduces its upper bound to the torus, where the power matrix gives \(s^{s/2}\), attained on the \(s\)-th roots.
The logarithmic cost per pair is therefore \(\log(s)/(s-1)\).
The pair mean of \((V_i+V_j)/2\) equals \(\bar V\), giving the half-distance coefficient.
The pair sum of the two positive parts gives the factor two before \(\bar H^+\).
For a pair of integral values the projective height subtracts the normalized log norm of their common ideal from the archimedean maximum.
This cost is bounded by either normalized principal log norm, even when one value is a unit.
In any orientation each subtracted \(V_i\) occurs at most \(s-1\) times, giving the allowance \(2\bar V\).

The three total weights are asymptotic to \(3M^2/\pi^2\), \(M/\zeta(2)\), and \(M\).
Splitting at \(\sqrt D\) bounds harmonic collision weight by \(2\sqrt D\), so \(s^2=o(\log(2d))\) suffices for both totient weights.
Cauchy–Schwarz with \(\sum_{m\le M}m/\varphi(m)=O(M)\) transfers the harmonic exceptional fraction to counting measure.
The nonnegative quantity \(\varphi(m)V_i\) is the log absolute resultant in the original field.
Averaging the finite harmonic inequality gives (2) with \(x=\mu\sum_i t_i/s\), and the ordinary totient numerator is at most \(M\) times the harmonic one.
For \(x\to0\), the chosen \(v\to\infty\) satisfies \(xv\le\sqrt{x}\) and gives \(K\ge2M\) eventually with \(\log K=O(\log(2d))\).
For a diverging scale \(U_d\) a fixed multiple of \(T\) gives \(O_L(1+x)=o(U_d)\).
Markov with the square root of a common vanishing bound for the scaled weighted means yields the uniform estimates on the retained intersection.

For consecutive depths the sum of the lower congruence indices over the pairs is \(s(s-1)(s+1)/6\), giving mean \((s+1)/3\).
When \(\mu B=o(s^2)\) the finite geometric sum gives \(x\le p\mu B/((p-1)s)=o(s)\).
Two distinct tail depths below the positive-part threshold would violate the norm bound on their difference and its triangle upper bound \(\log 2+H_i^++H_j^+\).
With \(\bar V\le e_ds\), at most \(\sqrt{e_d}s\) indices can exceed \(\sqrt{e_d}s\) in signed mean when \(e_d>0\).
This gives both signs uniformly on the remaining depths, also when all signed means vanish.
The floor for the explicit block puts \(\mu B\) between \(u^{3/2}/p\) and \(u^{3/2}\).
Voutier's bound gives \(u<3\log\log(3d)-\log2\), verifying \(s^2=o(\log(2d))\).
I checked the stated corollary at its point of use.
The prime torsion comparison follows from permutation of the primitive roots, while the cited adjacent-power bound concerns Haar integration.

For unrestricted block length each pair has normalized collision fractions \(O_L(1/\log(2d))\) and \(O_L(1/\sqrt{\log(2d)})\).
Linearity gives the same estimates on the conductor mean of the collision proportion independently of \(s\).
Markov and counting transfer make this proportion \(o(1)\) uniformly on common good orders.
Every two indices with \(H_i^+<(U-\log2)/2\) collide, so their number is \(o(s)\) when \(s\to\infty\).
Discarding all pairs incident to \(o(s)\) indices costs \(o(C)\).
Subtracting the remaining individual \(o(U)\) signed means or the smaller finite-place cost proves the directional and height bounds.
The mean of \(t_i\mu\) is \(o(U)\), allowing the same index removal for centering because the positive-part map is 1-Lipschitz.
In the block from \(\sqrt u/\mu\) to \(u/\mu\), integer depths give \(s=(\log u)/(2\log p)+O(1)\) and \(U=u+\tfrac12\log u+O_p(1)\).
The arithmetic mean satisfies \(x\le pu/((p-1)s)=o(U)\), even though the smallest powered measure is at least \(\sqrt u\).

In the block from \(u-2r\) to \(u-r\) each powered measure lies in \([e^{-2r},e^{-r}]\), while \(U/u\to1\) and \(s\to\infty\).
Using (2) on the unit scale, then Markov over indices, gives \(V_j=o(1)\) outside \(o(s)\) entries uniformly on retained conductors.
Combining these exceptions with those for the two partial means gives joint failure mass \(o(1)\) under the uniform distribution on depths times each conductor probability.
The smallest sum over the three conductor failure fractions is no larger than its depth average, so one depth on each seed works simultaneously for all weights.
Under failure of the gap the descent supplies reciprocal seeds preserving degree under every power.
The selected minimum thus has the original degree and conductor window, its positive measure tends to zero, and centering changes each partial mean by \(o(1)\).
For every prescribed finite nondecreasing \(F\), each fixed positive integer is eventually allowed in the proposed choice of \(r\).
Consequently \(r\to\infty\), \(r\le\sqrt u=o(u)\), and \(F(\log(1/\nu))\le F(2r)\le\sqrt u\).
The two partial means exceed this bound eventually since they are at least \((1/2-o(1))u\) on the good sets.
The sequence can depend on \(F\) and the cutoff multiplier.

For the dyadic refinement the product of the sum and difference is nonzero, has degree at most \(2d-1\), and is divisible by \(2^{k+1}\).
Taking its norm away from the excluded zeros and applying the factor-two bound on the difference of squares gives \(k\log2/2\).
The separate difference bound gives \((k-1)\log2\).
For the stated reciprocal convention a common phase makes both values real, so the absolute difference of their squares is bounded by the larger square.
This yields \((k+1)\log2/2\), in particular \(\log2\) at the first reciprocal step.
I found no gap in the six sections within their stated hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Primitive Vandermonde bounds](../../claims/Yin_C_G0147_v24.md#determinant) | Congruence depths, collision weight, determinant constant, directional means and finite-place cost. |
| [Finding](#finding) | [Common sparse window](../../claims/Yin_C_G0147_v24.md#window) | Both scales of the signed mean, normalization, transfer and simultaneous conductor set. |
| [Finding](#finding) | [Consecutive depths](../../claims/Yin_C_G0147_v24.md#depth) | Smaller-index average, two-sign threshold, arithmetic mean over powers and explicit upper depth. |
| [Finding](#finding) | [Average over pairs](../../claims/Yin_C_G0147_v24.md#pairs) | Collision proportion, both directions, projective height, centering and the block above the inverse scale. |
| [Finding](#finding) | [Selected minima](../../claims/Yin_C_G0147_v24.md#minima) | Original degree, single power for three weights, uniform signed means and diagonal choice for each function. |
| [Finding](#finding) | [Dyadic refinement](../../claims/Yin_C_G0147_v24.md#dyadic) | Degree and divisibility of the difference of squares, reciprocal rotation and first-step constant. |
| [Finding](#finding) | [Coefficient congruence and unit descent](../../claims/Yin_C_G0911_v1.md#digits) | Telescoping for full root lists and conditional selection of reciprocal seeds of full power degree. |
| [Finding](#finding) | [Finite harmonic norm inequality](../../claims/Yin_C_G0147_v6.md#harmonic) | Original-field resultant and constants at \(K\ge2M\). |
| [Finding](#finding) | [Primitive conductor weights](../../claims/Yin_C_G0147_v21.md#window) | Both totient normalizations and transfer to counting measure. |
| [Finding](#finding) | [Voutier's degree bound](../literature/Vou96/Yin_U001.md#vou96-u001) | Application of Corollary 2 to the original nontorsion minimum. |
| [Finding](#finding) | [Prime torsion comparison](../../claims/Yin_C_G0147_v22.md#profile) | Permutation of primitive roots at every exponent prime to the conductor. |
| [Finding](#finding) | [Haar bound for adjacent powers](../../claims/Yin_C_G0917_v5.md#powers) | Domains of integration and dependence on the divisibility index. |
